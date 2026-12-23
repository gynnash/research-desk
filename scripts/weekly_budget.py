"""Durable request reservations shared by the topics in one scheduled slot.

The producer writes its own ledger before forwarding. A separate slot record is
written first and survives deleting or archiving the research result directories.
Only the existing workspace-global request lock may surround check + reserve.
"""
from datetime import datetime
import re

import offline as store


LIMIT = 500
CODE = 'weekly_request_limit'
DIRECTORY = 'config/local/weekly-request-budget'
SLOT = re.compile(r'(?:(\d{8}-\d{4})|replay-(\d{8}-\d{4})-[1-9][0-9]{0,19})')
REQUEST = re.compile(r'[A-Za-z0-9_.:-]{1,200}')
STAGES = {'research', 'insight'}


class Cutoff(store.OfflineError):
    """An attempted request was blocked by the scheduled occurrence cap."""


def _valid_slot(slot):
    match = SLOT.fullmatch(slot) if isinstance(slot, str) else None
    if match is None:
        return False
    try:
        datetime.strptime(match.group(1) or match.group(2), '%Y%m%d-%H%M')
    except ValueError:
        return False
    return True


def _valid_pair(topic, cycle_id):
    return all(isinstance(value, str) and store.SAFE_ID.fullmatch(value)
               for value in (topic, cycle_id))


def _base(slot):
    if not _valid_slot(slot):
        raise store.OfflineError('定时请求预算的时间槽无效')
    return DIRECTORY + '/' + slot


def _binding(root, slot):
    record = store.checked_yaml(root, _base(slot) + '/binding.yaml')
    if (not isinstance(record, dict)
            or set(record) != {'schema_version', 'slot', 'cycles', 'legacy_reservations'}
            or type(record['schema_version']) is not int or record['schema_version'] != 1
            or record['slot'] != slot or type(record['legacy_reservations']) is not int
            or record['legacy_reservations'] < 0 or not isinstance(record['cycles'], dict)
            or not record['cycles'] or not all(_valid_pair(*pair) and pair[1] == pair[0] + '-' + slot
                                               for pair in record['cycles'].items())):
        raise store.OfflineError('定时请求预算绑定损坏')
    return record


def binding_for(root, topic, cycle_id):
    if not _valid_pair(topic, cycle_id):
        raise store.OfflineError('定时请求预算的主题或轮次无效')
    prefix = topic + '-'
    slot = cycle_id[len(prefix):] if cycle_id.startswith(prefix) else ''
    if not _valid_slot(slot):
        return None
    directory = store.safe_path(root, _base(slot))
    if not directory.exists():
        return None
    binding = _binding(root, slot)
    return binding if binding['cycles'].get(topic) == cycle_id else None


def _run_path(run_id):
    if not isinstance(run_id, str) or re.fullmatch(r'[1-9][0-9]{0,30}', run_id) is None:
        raise store.OfflineError('GitHub 定期运行 ID 无效')
    return DIRECTORY + '/runs/' + run_id + '.yaml'


def occurrence_for_run(root, run_id):
    path = _run_path(run_id)
    if not store.safe_path(root, path).exists():
        return None
    value = store.checked_yaml(root, path)
    if (not isinstance(value, dict) or set(value) != {'run_id', 'slot'}
            or value['run_id'] != run_id or not _valid_slot(value['slot'])):
        raise store.OfflineError('GitHub 定期运行绑定损坏')
    binding = _binding(root, value['slot'])
    return binding['slot'], list(binding['cycles'].items())


def bind(root, slot, pairs, run_id=None):
    """Create a permanent binding before any topic can request a model."""
    base = _base(slot)
    pairs = list(pairs)
    if (not pairs or any(not _valid_pair(*pair) or pair[1] != pair[0] + '-' + slot for pair in pairs)
            or len(dict(pairs)) != len(pairs)):
        raise store.OfflineError('定时请求预算的轮次不属于此时间槽')
    from batch import cycle_request_usage, global_budget_lock
    with global_budget_lock(root):
        directory = store.safe_path(root, base)
        prior = occurrence_for_run(root, run_id) if run_id is not None else None
        if prior is not None and (prior[0] != slot or dict(prior[1]) != dict(pairs)):
            raise store.OfflineError('GitHub 定期运行不能绑定到不同时间槽或主题')
        if directory.exists():
            record = _binding(root, slot)
            if record['cycles'] != dict(pairs):
                raise store.OfflineError('定时请求预算已绑定不同的研究主题，不允许重置')
        else:
            # Old retained events on these exact cycles count toward the migration cap.
            # Their historic monthly accounting remains unchanged.
            legacy = sum(cycle_request_usage(root, topic, cycle)['total'] for topic, cycle in pairs)
            record = {'schema_version': 1, 'slot': slot, 'cycles': dict(pairs),
                      'legacy_reservations': legacy}
            store.save_yaml(root, base + '/binding.yaml', record)
        if run_id is not None and prior is None:
            store.save_yaml(root, _run_path(run_id), {'run_id': run_id, 'slot': slot})
        return record


def _reservations(root, binding):
    directory = _base(binding['slot']) + '/events'
    path = store.safe_path(root, directory)
    if not path.exists():
        return set()
    result = set()
    paths = sorted(path.glob('*.yaml'))
    names = {p.name for p in paths}
    if any(marker.name[:-7] not in names for marker in path.glob('*.yaml.sha256')):
        raise store.OfflineError('定时请求预留校验文件无对应记录')
    for index, event_path in enumerate(paths, 1):
        if event_path.name != '%06d.yaml' % index:
            raise store.OfflineError('定时请求预留编号不连续')
        event = store.checked_yaml(root, directory + '/' + event_path.name)
        if not isinstance(event, dict) or set(event) != {'topic', 'cycle_id', 'stage', 'request_id'}:
            raise store.OfflineError('定时请求预留格式无效')
        topic, cycle_id, stage, request_id = (event[k] for k in
                                              ('topic', 'cycle_id', 'stage', 'request_id'))
        if (not _valid_pair(topic, cycle_id) or binding['cycles'].get(topic) != cycle_id
                or not isinstance(stage, str) or stage not in STAGES
                or not isinstance(request_id, str) or REQUEST.fullmatch(request_id) is None
                or (topic, cycle_id, stage, request_id) in result):
            raise store.OfflineError('定时请求预留身份无效或重复')
        result.add((topic, cycle_id, stage, request_id))
    return result


def snapshot(root, topic, cycle_id):
    binding = binding_for(root, topic, cycle_id)
    if binding is None:
        return None
    used = binding['legacy_reservations'] + len(_reservations(root, binding))
    return {'slot': binding['slot'], 'reserved_calls': used, 'limit': LIMIT}


def exempt_from_monthly(root, topic, cycle_id, stage, event, cache, *, identity_field):
    """Only verified locally bound weekly reservations leave the monthly bucket.

    A fresh fork/restored checkout can retain public producer rows without their
    private slot journal. Treat these conservatively as monthly rather than
    granting unproven credits. An invalid otherwise-present journal fails closed.
    """
    if 'weekly_budget_slot' not in event:
        return False
    slot, request_id = event['weekly_budget_slot'], event.get(identity_field)
    if (not _valid_slot(slot) or not _valid_pair(topic, cycle_id)
            or cycle_id != topic + '-' + slot or stage not in STAGES
            or not isinstance(request_id, str) or REQUEST.fullmatch(request_id) is None):
        raise store.OfflineError('请求账本的周预算身份无效')
    if slot not in cache:
        path = store.safe_path(root, _base(slot))
        binding = _binding(root, slot) if path.exists() else None
        cache[slot] = _reservations(root, binding) if binding is not None else set()
    return (topic, cycle_id, stage, request_id) in cache[slot]


def reserve(root, topic, cycle_id, stage, request_id, *, verify_only=False):
    """Check and reserve one request; caller holds the workspace-global lock."""
    binding = binding_for(root, topic, cycle_id)
    if binding is None:
        return None  # Separate policy continues for unrelated/manual work.
    if stage not in STAGES or not isinstance(request_id, str) or REQUEST.fullmatch(request_id) is None:
        raise store.OfflineError('定时请求的阶段或编号无效')
    reservations = _reservations(root, binding)
    identity = (topic, cycle_id, stage, request_id)
    if identity in reservations:
        # The producer ledger might have been archived or lost. Without its
        # original completion proof we must not reuse this reservation.
        raise store.OfflineError('定时请求已预留但原账本无法证明结果，不自动重发')
    if binding['legacy_reservations'] + len(reservations) >= LIMIT:
        raise Cutoff(CODE)
    if not verify_only:
        store.save_yaml(root, '%s/events/%06d.yaml' % (_base(binding['slot']), len(reservations) + 1),
                        dict(zip(('topic', 'cycle_id', 'stage', 'request_id'), identity)))
    return binding['slot']
