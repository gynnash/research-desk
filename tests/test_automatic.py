"""Persistent scheduled orchestration; sources/models/auth are all injected."""

from datetime import datetime
import json
from pathlib import Path
import socket
import sys
import tempfile
import unittest
from unittest.mock import Mock, patch

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import automatic
import membership
import offline as store
import workbench


class ScheduledPipeline(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory(prefix='researchdesk-automatic-')
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name).resolve()
        (self.root / 'config').mkdir()
        (self.root / workbench.SYSTEM_CONFIG).write_bytes((workbench.REPOSITORY / workbench.SYSTEM_CONFIG).read_bytes())
        workbench.initialize(self.root)
        for target, name in ((socket, 'create_connection'), (socket.socket, 'connect'),
                             (membership, 'MembershipClient')):
            guard = patch.object(target, name, side_effect=AssertionError('No real source, auth or model access'))
            guard.start()
            self.addCleanup(guard.stop)
        self.collector = Mock(return_value={'status': 'collected', 'records': [{'key': 'paper'}],
                                            'discovery_status': 'complete'})
        self.researcher = Mock(return_value={'status': 'complete',
            'items': [{'status': 'summarized'}], 'summary_paths': ['summary.md'],
            'reserved_calls': 2, 'completed_calls': 2})
        self.insight = Mock(return_value={'status': 'complete', 'model_request_count': 2,
                                          'receipt_path': 'accepted.yaml'})
        self.health = Mock(return_value={'membership_authorized': True, 'model_calls': 0})
        self.now = datetime.fromisoformat('2026-11-06T09:00:00+08:00')

    def local(self):
        return yaml.safe_load((self.root / workbench.LOCAL_CONFIG).read_text())

    def update(self, changes):
        value = workbench.merge_config(self.local(), changes)
        workbench._write(self.root / workbench.LOCAL_CONFIG, workbench._yaml(value))

    def run_pipeline(self, **kwargs):
        return automatic.run(self.root, collector=self.collector, researcher=self.researcher,
                             insight_runner=self.insight, health_checker=self.health, now=self.now, **kwargs)

    def test_increasing_default_insight_timeout_preserves_an_existing_cycle(self):
        target = self.root / workbench.SYSTEM_CONFIG
        system = workbench._read(target)
        system['insight']['codex']['timeout_seconds'] = 240
        target.write_bytes(workbench._yaml(system))
        identity = 'older-insight-timeout'
        first = self.run_pipeline(event='manual', cycle_id=identity, operation='collect')
        self.assertEqual(first['status'], 'collected')
        system['insight']['codex']['timeout_seconds'] = 900
        target.write_bytes(workbench._yaml(system))
        resumed = self.run_pipeline(event='manual', cycle_id=identity)
        self.assertEqual(resumed['status'], 'complete')
        config = workbench._read(self.root / self.insight.call_args.args[1])
        self.assertEqual(config['codex']['timeout_seconds'], 240)

    def test_disabled_schedule_never_initializes_sources_or_membership(self):
        result = self.run_pipeline()
        self.assertEqual(result['status'], 'skipped')
        self.assertEqual(result['reason'], 'automation_disabled')
        self.assertIsNone(result['receipt_path'])
        self.collector.assert_not_called()
        self.researcher.assert_not_called()
        self.insight.assert_not_called()

    def test_manual_weekly_replay_runs_all_topics_with_independent_budget(self):
        import weekly_budget

        second = 'world-model'
        self.update({'automation': {'enabled': True, 'topics': ['agent_memory', second],
                        'weekly': {'weekdays': [5], 'time': '09:00', 'timezone': 'Asia/Shanghai'}},
                    'research_topics': {'topics': {second: {'name': 'Fixture World Model',
                        'description': 'Fixture topic.', 'scope': ['Fixture'],
                        'keywords': ['fixture'], 'enabled': True}}}})
        scheduled = self.run_pipeline(schedule_run_id='101', schedule_created_at=self.now)
        self.assertTrue(all(r['cycle_id'].endswith('20261106-0900') for r in scheduled['runs']))
        collected = self.collector.call_count
        fresh = self.run_pipeline(event='manual', weekly_replay=True,
                                  schedule_run_id='102', schedule_created_at=self.now)
        self.assertEqual(fresh['status'], 'complete')
        self.assertEqual(fresh['weekly_budget'], {
            'slot': 'replay-20261106-0900-102', 'limit': 500, 'reserved_calls': 0})
        self.assertEqual([r['cycle_id'] for r in fresh['runs']], [
            'agent_memory-replay-20261106-0900-102', 'world-model-replay-20261106-0900-102'])
        self.assertEqual(self.collector.call_count, collected + 2)
        for run in fresh['runs']:
            frozen = store.checked_yaml(self.root, run['context_path'])
            self.assertEqual(frozen['insight_config']['codex']['timeout_seconds'], 900)
            self.assertEqual(frozen['research_config']['budget']['timeout_seconds'], 240)
        slot, pairs = weekly_budget.occurrence_for_run(self.root, '102')
        with automatic.request_budget.global_budget_lock(self.root):
            for topic, cycle in pairs:
                weekly_budget.reserve(self.root, topic, cycle, 'insight', topic)
        repeat = self.run_pipeline(event='manual', weekly_replay=True, schedule_run_id='102',
                                   schedule_created_at=self.now)
        self.assertEqual(weekly_budget.snapshot(self.root, *pairs[0])['reserved_calls'], 2)
        self.assertEqual(weekly_budget.snapshot(self.root, 'agent_memory',
                         'agent_memory-20261106-0900')['reserved_calls'], 0)
        self.assertEqual(self.collector.call_count, collected + 2)
        self.assertTrue(slot.startswith('replay-'))

    def test_weekly_cap_only_is_terminal_and_does_not_launch_insight(self):
        self.update({'automation': {'enabled': True,
                                    'weekly': {'weekdays': [5], 'time': '08:15', 'timezone': 'Asia/Shanghai'}}})
        self.researcher.return_value = dict(self.researcher.return_value, status='truncated')
        first = self.run_pipeline(schedule_run_id='42', schedule_created_at=self.now)
        self.assertEqual(first['status'], 'truncated')
        self.assertTrue(first['terminal'])
        self.assertTrue(first['weekly_budget_cutoff'])
        self.assertEqual(first['summary_count'], 1)
        self.assertEqual(first['stages']['insight']['status'], 'skipped')
        self.assertFalse(first['production_accepted'])
        self.insight.assert_not_called()
        self.now = datetime.fromisoformat('2026-11-13T09:00:00+08:00')
        replay = self.run_pipeline(schedule_run_id='42', schedule_created_at=self.now)
        self.assertEqual(replay['cycle_id'], first['cycle_id'])
        self.assertEqual(replay['status'], 'truncated')
        self.assertTrue(replay['cached'])
        self.researcher.assert_called_once()
        same_slot = self.run_pipeline(schedule_run_id='43',
            schedule_created_at=datetime.fromisoformat('2026-11-06T09:00:00+08:00'))
        self.assertEqual(same_slot['cycle_id'], first['cycle_id'])
        self.update({'automation': {'topics': ['agent_memory', 'fixture-retrieval'],
                                    'weekly': {'weekdays': [5], 'time': '08:45', 'timezone': 'Asia/Shanghai'}},
                     'research_topics': {'topics': {'fixture-retrieval': {'name': 'Retrieval',
                         'enabled': True, 'description': 'Fixture.', 'scope': ['Retrieval'],
                         'keywords': ['retrieval']}}}})
        frozen = self.run_pipeline(schedule_run_id='42', schedule_created_at=self.now,
                                   trigger_cron='15 8 * * 5', trigger_timezone='Asia/Shanghai')
        self.assertEqual(frozen['cycle_id'], first['cycle_id'])
        self.assertEqual(frozen['status'], 'truncated')
        self.assertNotIn('runs', frozen)
        self.researcher.assert_called_once()

    def test_weekly_resolved_once_using_original_creation_not_late_retry_clock(self):
        self.update({'automation': {'enabled': True,
                                    'weekly': {'weekdays': [5], 'time': '08:15', 'timezone': 'Asia/Shanghai'}}})
        created = self.now
        self.now = datetime.fromisoformat('2026-11-13T09:00:00+08:00')
        first = self.run_pipeline(schedule_run_id='42', schedule_created_at=created)
        self.assertEqual(first['cycle_id'], 'agent_memory-20261106-0815')
        self.assertEqual(first['status'], 'complete')

    def test_true_failure_with_a_weekly_cutoff_does_not_hide_the_failure(self):
        self.update({'automation': {'enabled': True,
                                    'weekly': {'weekdays': [5], 'time': '08:15', 'timezone': 'Asia/Shanghai'}}})
        self.researcher.return_value = dict(self.researcher.return_value, status='partial',
                                            weekly_budget_cutoff=True,
                                            items=[{'status': 'blocked', 'reason': 'unknown_request'}])
        first = self.run_pipeline()
        self.assertEqual(first['status'], 'research_incomplete')
        self.assertNotIn(first['status'], automatic.SUCCESS_STATUSES)
        self.assertTrue(first['weekly_budget_cutoff'])
        self.assertFalse(first['terminal'])
        self.insight.assert_not_called()

    def test_exact_weekly_limit_with_all_work_completed_is_not_truncated(self):
        self.update({'automation': {'enabled': True,
                                    'weekly': {'weekdays': [5], 'time': '08:15', 'timezone': 'Asia/Shanghai'}}})
        with patch.object(automatic.weekly_budget, 'snapshot', return_value={
                'slot': '20261106-0815', 'reserved_calls': 500, 'limit': 500}):
            result = self.run_pipeline()
        self.assertEqual(result['status'], 'complete')
        self.assertNotIn('weekly_budget_cutoff', result)
        self.assertEqual(result['weekly_budget']['reserved_calls'], 500)

    def test_multi_topic_weekly_cutoff_retains_genuine_failure(self):
        secondary = 'fixture-retrieval'
        self.update({'automation': {'enabled': True, 'topics': ['agent_memory', secondary],
                                    'weekly': {'weekdays': [5], 'time': '08:15', 'timezone': 'Asia/Shanghai'}},
                     'research_topics': {'topics': {secondary: {'name': 'Retrieval',
                         'enabled': True, 'description': 'Fixture.', 'scope': ['Retrieval'],
                         'keywords': ['retrieval']}}}})
        self.researcher.side_effect = [{'status': 'truncated', 'items': [], 'summary_paths': []},
                                       RuntimeError('fixture')]

        result = self.run_pipeline()
        self.assertEqual([child['status'] for child in result['runs']], ['truncated', 'failed'])
        self.assertEqual(result['status'], 'partial')
        self.assertTrue(result['weekly_budget_cutoff'])
        self.assertNotIn(result['status'], automatic.SUCCESS_STATUSES)
        self.insight.assert_not_called()

    def test_insight_weekly_cutoff_saves_summary_without_admission(self):
        self.update({'automation': {'enabled': True,
                                    'weekly': {'weekdays': [5], 'time': '08:15', 'timezone': 'Asia/Shanghai'}}})
        self.insight.return_value = {'status': 'truncated', 'reason': 'weekly_request_limit',
                                     'failure_phase': 'review', 'model_request_count': 1}
        admit = Mock(side_effect=AssertionError('No Insight proof to admit'))
        first = self.run_pipeline(admitter=admit)
        self.assertEqual(first['status'], 'truncated')
        self.assertEqual(first['reason'], 'weekly_request_limit')
        self.assertEqual(first['stages']['research']['count'], 1)
        self.assertEqual(first['stages']['insight']['failure_phase'], 'review')
        self.assertTrue(first['terminal'])
        self.assertFalse(first['production_accepted'])
        admit.assert_not_called()

    def test_selected_topics_freeze_independent_cycles_and_resume_without_repeating_completed_models(self):
        secondary = 'fixture-retrieval'
        direction = {'name': 'Retrieval', 'enabled': True, 'description': 'Offline fixture.',
                     'scope': ['Retrieval'], 'keywords': ['retrieval']}
        self.update({'automation': {'enabled': True, 'topics': ['agent_memory', secondary],
                                    'weekly': {'weekdays': [5], 'time': '08:15', 'timezone': 'Asia/Shanghai'}},
                     'research_topics': {'topics': {secondary: direction}}})
        researched = []

        def study(root, path, identity, profile):
            topic = store.load_yaml(root / path)['topic']
            researched.append(topic)
            if researched == ['agent_memory']:
                raise store.OfflineError('Fixture interruption')
            return self.researcher.return_value

        self.researcher.side_effect = study
        old = self.run_pipeline(trigger_cron='0 19 * * 1,4')
        self.assertEqual(old['reason'], 'schedule_trigger_mismatch')
        self.collector.assert_not_called()
        first = self.run_pipeline(trigger_cron='15 8 * * 5', trigger_timezone='Asia/Shanghai')
        self.assertEqual(first['status'], 'partial')
        self.assertEqual([(run['topic'], run['status']) for run in first['runs']],
                         [('agent_memory', 'failed'), (secondary, 'complete')])
        for item in first['runs']:
            topic = item['topic']
            self.assertEqual(item['cycle_id'], topic + '-20261106-0815')
            context = store.checked_yaml(self.root, item['context_path'])
            self.assertEqual(context['research_config']['topic'], topic)
            self.assertEqual(context['insight_config']['topic'], topic)
            self.assertEqual(set(context['selected_topic']['topics']), {topic})

        self.update({'research_topics': {'topics': {'unrelated': dict(direction, name='Unrelated')}}})
        retried = self.run_pipeline()
        self.assertEqual(retried['status'], 'complete')
        self.assertEqual(researched, ['agent_memory', secondary, 'agent_memory'])
        self.assertEqual(self.insight.call_count, 2)
        self.assertTrue(retried['runs'][1]['cached'])
        self.assertNotIn('runs', self.run_pipeline(event='manual', operation='health', trigger_cron='ignored'))
        manual = self.run_pipeline(event='manual', operation='collect', cycle_id='manual')
        self.assertEqual((manual['topic'], manual['status']), ('agent_memory', 'collected'))
        self.assertNotIn('runs', manual)

    def test_fall_back_occurrences_share_one_cycle_for_automatic_run_and_catchup(self):
        self.update({'automation': {'enabled': True, 'activated_at': '2026-11-01T00:00:00-04:00',
                                    'weekly': {'weekdays': [7], 'time': '01:30', 'timezone': 'America/New_York'}}})
        self.now = datetime.fromisoformat('2026-11-01T05:30:00+00:00')
        first = self.run_pipeline()
        self.assertEqual(first['cycle_id'], 'agent_memory-20261101-0130')
        self.now = datetime.fromisoformat('2026-11-01T06:30:00+00:00')
        repeated = self.run_pipeline()
        self.assertEqual(repeated['cycle_id'], first['cycle_id'])
        self.assertTrue(repeated['cached'])
        self.assertEqual(self.researcher.call_count, 1)
        catchup = self.run_pipeline(event='manual', operation='catchup')
        self.assertEqual(catchup['reason'], 'no_due_slot')

    def test_cycle_budget_can_cover_multiple_sdk_tool_requests_without_raising_defaults(self):
        self.update({'research': {'budget': {
            'max_calls_per_cycle': 24, 'insight_max_calls': 12}}})
        result = self.run_pipeline(event='manual', operation='collect', cycle_id='larger-sdk-budget')
        self.assertEqual(result['status'], 'collected')
        context = store.checked_yaml(self.root, result['context_path'])
        self.assertEqual(context['research_config']['budget']['insight_max_calls'], 12)
        self.assertEqual(context['research_config']['budget']['max_calls_per_cycle'], 24)
        self.researcher.assert_not_called()
        self.insight.assert_not_called()

    def test_evidence_gate_upgrade_stops_unfinished_legacy_cycle_without_rewriting_it(self):
        system = self.root / workbench.SYSTEM_CONFIG
        current = system.read_bytes()
        previous = workbench._read(system)
        previous['insight'].pop('prompts')
        previous['insight']['review_policy'] = 'accuracy_only'
        previous['insight']['generation']['target_words'] = [3000, 4500]
        workbench._write(system, workbench._yaml(previous))

        cycle_id = 'older-insight-prompt'
        first = self.run_pipeline(event='manual', operation='collect', cycle_id=cycle_id)
        self.assertEqual(first['status'], 'collected')
        context_path = self.root / first['context_path']
        frozen_path = self.root / 'config' / 'local' / 'automation' / cycle_id / 'insight.yaml'
        saved_context, saved_prompt = context_path.read_bytes(), frozen_path.read_bytes()

        workbench._write(system, current)
        resumed = self.run_pipeline(event='manual', operation='run', cycle_id=cycle_id)
        self.assertEqual(resumed['status'], 'blocked')
        self.assertEqual(resumed['reason'], 'legacy_generation_frozen')
        self.researcher.assert_not_called()
        self.insight.assert_not_called()
        self.assertEqual(context_path.read_bytes(), saved_context)
        self.assertEqual(frozen_path.read_bytes(), saved_prompt)

    def test_v7_upgrade_reuses_frozen_v6_without_rewriting_it(self):
        import harness

        system = self.root / workbench.SYSTEM_CONFIG
        new = workbench._read(system)
        new['insight']['prompts'] = {'version': harness.NARRATIVE_ADVISORY_PROMPT_VERSION}
        old = workbench.merge_config(new, {'insight': {
            'prompts': {'version': harness.NARRATIVE_WARN_PROMPT_VERSION}}})
        workbench._write(system, workbench._yaml(old))
        cycle_id = 'frozen-v6-before-v7'
        collected = self.run_pipeline(event='manual', operation='collect', cycle_id=cycle_id)
        workbench._write(system, workbench._yaml(new))
        result = self.run_pipeline(event='manual', operation='run', cycle_id=cycle_id)
        self.assertEqual(result['status'], 'complete')
        self.assertEqual(result['context_sha256'], collected['context_sha256'])
        frozen = workbench._read(self.root / self.insight.call_args.args[1])
        self.assertEqual(frozen['prompts']['version'], harness.NARRATIVE_WARN_PROMPT_VERSION)

    def test_advisory_default_preserves_an_explicit_concise_insight_cycle(self):
        system = self.root / workbench.SYSTEM_CONFIG
        current = workbench._read(system)
        current['insight']['prompts']['version'] = 'codex-insight-v3'
        previous = workbench.merge_config(current, {'insight': {'prompts': {'version': 'codex-insight-v2'},
                                                               'review_policy': 'accuracy_only'}})
        workbench._write(system, workbench._yaml(previous))
        cycle_id = 'concise-insight-prompt'
        first = self.run_pipeline(event='manual', operation='collect', cycle_id=cycle_id)
        workbench._write(system, workbench._yaml(current))
        resumed = self.run_pipeline(event='manual', operation='run', cycle_id=cycle_id)
        self.assertEqual(resumed['status'], 'complete')
        self.assertEqual(first['context_sha256'], resumed['context_sha256'])
        frozen = workbench._read(self.root / self.insight.call_args.args[1])
        self.assertEqual(frozen['prompts']['version'], 'codex-insight-v2')

    def test_latest_slot_runs_once_and_freezes_selected_topic_without_private_configuration(self):
        private_profile = str(self.root.parent / 'private-member-profile')
        self.update({'automation': {'enabled': True},
            'runtime': {'membership': {'profile': private_profile}},
            'writing_style': 'PRIVATE AUTHOR STYLE MUST STAY LOCAL',
            'research_topics': {'topics': {'private_direction': {
                'name': 'Private unrelated direction', 'enabled': False,
                'description': 'Must not appear in public evidence context.',
                'scope': ['Private plans'], 'keywords': ['private-word']}}}})
        result = self.run_pipeline()
        self.assertEqual(result['status'], 'complete')
        self.assertTrue(result['terminal'])
        self.assertEqual(result['cycle_id'], 'agent_memory-20261102-0900')
        self.assertEqual(result['collection_count'], 1)
        self.assertEqual(result['summary_count'], 1)
        self.assertFalse(result['production_accepted'])
        self.assertEqual(result['admission_status'], 'disabled')
        self.assertNotIn('model_calls', result, 'real execution cannot falsely report zero calls')
        context = store.checked_yaml(self.root, result['context_path'])
        self.assertEqual(set(context['selected_topic']['topics']), {'agent_memory'})
        self.assertEqual(set(yaml.safe_load(context['topics_yaml_text'])['topics']), {'agent_memory'})
        public_text = json.dumps(context)
        for forbidden in ('private_direction', private_profile, 'PRIVATE AUTHOR STYLE', 'state_directory'):
            self.assertNotIn(forbidden, public_text)
        self.assertTrue(context['research_config_path'].startswith('config/local/automation/'))
        self.assertEqual(self.collector.call_args.args[1], context['research_config_path'])
        self.assertEqual(self.researcher.call_args.kwargs['profile'], Path(private_profile))
        self.assertEqual(self.insight.call_args.args[1], context['insight_config_path'])
        second = self.run_pipeline()
        self.assertTrue(second['cached'])
        self.assertEqual(second['cycle_id'], result['cycle_id'])
        self.assertEqual(self.collector.call_count, 1)
        self.assertEqual(self.researcher.call_count, 1)
        self.assertEqual(self.insight.call_count, 1)

    def test_user_and_system_edits_automatically_apply_to_the_next_new_round(self):
        self.run_pipeline(event='manual', cycle_id='first')
        self.update({'research': {'discovery': {'max_documents': 2}}})
        inherited = self.local()
        inherited['research'].pop('window')
        workbench._write(self.root / workbench.LOCAL_CONFIG, workbench._yaml(inherited))
        system = yaml.safe_load((self.root / workbench.SYSTEM_CONFIG).read_text())
        system['research']['window']['days'] = 45
        (self.root / workbench.SYSTEM_CONFIG).write_bytes(workbench._yaml(system))
        seen = []
        self.collector.side_effect = lambda root, path, identity: (
            seen.append(store.load_yaml(root / path)) or
            {'status': 'empty', 'records': [], 'discovery_status': 'complete'})
        result = self.run_pipeline(event='manual', cycle_id='second')
        self.assertEqual(result['status'], 'no_new')
        self.assertEqual(seen[0]['discovery']['max_documents'], 2)
        self.assertEqual(seen[0]['window']['days'], 45)
        self.assertEqual(self.insight.call_count, 1)

    def test_changed_configuration_blocks_only_the_old_incomplete_round_without_new_calls(self):
        self.researcher.side_effect = store.OfflineError('Private provider failure')
        first = self.run_pipeline(event='manual', cycle_id='first')
        self.assertEqual(first['status'], 'failed')
        self.assertFalse(first['terminal'])
        self.assertFalse((self.root / automatic._base('agent_memory', 'first') / 'receipt.yaml').exists())
        self.update({'models': {'generation': 'fixture-new-generator'}})
        second = self.run_pipeline(event='manual', cycle_id='first')
        self.assertEqual(second['status'], 'blocked')
        self.assertEqual(second['reason'], 'configuration_changed')
        self.assertEqual(self.collector.call_count, 1)
        self.assertEqual(self.researcher.call_count, 1)
        self.insight.assert_not_called()
        self.researcher.side_effect = None
        newer = self.run_pipeline(event='manual', cycle_id='next-cycle')
        self.assertEqual(newer['status'], 'complete')
        self.assertEqual(self.researcher.call_count, 2)

    def test_unchanged_interrupted_round_reuses_frozen_config_and_keeps_attempts(self):
        self.insight.side_effect = [store.OfflineError('Network interrupted'),
                                    {'status': 'complete', 'model_request_count': 2}]
        first = self.run_pipeline(event='manual', cycle_id='first')
        old_receipt = (self.root / first['receipt_path']).read_bytes()
        context = (self.root / first['context_path']).read_bytes()
        second = self.run_pipeline(event='manual', cycle_id='first')
        self.assertEqual(second['status'], 'complete')
        self.assertEqual((self.root / first['receipt_path']).read_bytes(), old_receipt)
        self.assertEqual((self.root / first['context_path']).read_bytes(), context)
        self.assertEqual(self.insight.call_count, 2)
        self.assertEqual(self.collector.call_args_list[0].args, self.collector.call_args_list[1].args)
        self.assertEqual(second['attempt'], 2)

    def test_prepare_runs_under_the_pipeline_lock_before_reading_configuration(self):
        calls = []
        def prepare():
            with self.assertRaises(store.OfflineError):
                with automatic.pipeline_lock(self.root):
                    self.fail('The whole workbench must already be locked')
            self.update({'automation': {'enabled': True}})
            calls.append('prepared')
        result = self.run_pipeline(prepare=prepare)
        self.assertEqual(calls, ['prepared'])
        self.assertEqual(result['status'], 'complete')

    def test_enabling_admission_promotes_cached_real_results_without_any_model_stage(self):
        first = self.run_pipeline(event='manual', cycle_id='first')
        original = (self.root / first['receipt_path']).read_bytes()
        self.update({'admission': {'enabled': True}})
        admitter = Mock(return_value={'production_accepted': True,
            'receipt_path': 'reports/agent_memory/admissions/first/accepted.yaml'})
        promoted = self.run_pipeline(event='manual', cycle_id='first', admitter=admitter)
        self.assertTrue(promoted['production_accepted'])
        self.assertEqual(promoted['admission_status'], 'accepted')
        self.assertEqual((self.root / first['receipt_path']).read_bytes(), original)
        self.assertNotEqual(promoted['receipt_path'], first['receipt_path'])
        cached = self.run_pipeline(event='manual', cycle_id='first', admitter=admitter)
        self.assertTrue(cached['cached'])
        self.assertTrue(cached['production_accepted'])
        self.assertEqual(cached['receipt_path'], promoted['receipt_path'])
        self.assertEqual(self.collector.call_count, 1)
        self.assertEqual(self.researcher.call_count, 1)
        self.assertEqual(self.insight.call_count, 1)
        admitter.assert_called_once_with(self.root, 'agent_memory', 'first')

    def test_failed_admission_retries_only_the_admission_without_sources_auth_or_models(self):
        self.update({'admission': {'enabled': True}})
        admitter = Mock(side_effect=[store.OfflineError('Fixture formal conflict'),
            {'production_accepted': True,
             'receipt_path': 'reports/agent_memory/admissions/first/accepted.yaml'}])
        first = self.run_pipeline(event='manual', cycle_id='first', admitter=admitter)
        self.assertEqual(first['status'], 'failed')
        self.assertEqual(first['failed_stage'], 'admission')
        first_bytes = (self.root / first['receipt_path']).read_bytes()
        second = self.run_pipeline(event='manual', operation='catchup', cycle_id='first', admitter=admitter)
        self.assertEqual(second['status'], 'complete')
        self.assertTrue(second['production_accepted'])
        self.assertEqual((self.root / first['receipt_path']).read_bytes(), first_bytes)
        for stage in (self.collector, self.health, self.researcher, self.insight):
            self.assertEqual(stage.call_count, 1)

    def test_rejected_research_stops_before_insight_and_failed_collection_is_not_no_new(self):
        self.researcher.return_value = {'status': 'failed', 'items': [{'status': 'reject'}], 'summary_paths': []}
        rejected = self.run_pipeline(event='manual', cycle_id='rejected')
        self.assertEqual(rejected['status'], 'research_rejected')
        self.assertTrue(rejected['terminal'])
        self.insight.assert_not_called()
        self.collector.return_value = {'status': 'empty', 'records': [], 'discovery_status': 'failed'}
        missing = self.run_pipeline(event='manual', cycle_id='missing')
        self.assertEqual(missing['status'], 'collection_incomplete')
        self.assertFalse(missing['terminal'])

    def test_all_oversized_papers_are_terminal_without_insight(self):
        self.researcher.return_value = {'status': 'complete', 'summary_paths': [],
            'items': [{'status': 'skipped', 'reason': 'paper_input_too_large'}]}
        skipped = self.run_pipeline(event='manual', cycle_id='oversized')
        self.assertEqual(skipped['status'], 'no_insight')
        self.assertTrue(skipped['terminal'])
        self.assertEqual(skipped['stages']['research']['skipped_papers'], 1)
        self.insight.assert_not_called()

    def test_empty_bounded_scan_is_terminal_when_all_papers_are_oversized(self):
        self.collector.return_value = {'status': 'empty', 'records': [], 'discovery_status': 'partial',
                                       'skipped_papers': 2}
        result = self.run_pipeline(event='manual', cycle_id='oversized-at-collection')
        self.assertEqual(result['status'], 'no_new')
        self.assertTrue(result['terminal'])
        self.assertEqual(result['stages']['collection']['skipped_papers'], 2)
        self.health.assert_not_called()
        self.researcher.assert_not_called()

    def test_research_item_failure_does_not_block_insight_or_admission(self):
        self.update({'admission': {'enabled': True}})
        self.researcher.return_value = {'status': 'partial', 'summary_paths': ['summary.md'],
            'items': [{'key': 'healthy', 'status': 'summarized'},
                      {'key': 'failed-paper', 'status': 'blocked', 'reason': 'unknown_request',
                       'request_diagnostic': {'phase': 'inference', 'code': 'network_error',
                                              'request_id': 'PRIVATE'}}]}
        admit = Mock(return_value={'production_accepted': True, 'receipt_path': 'formal.yaml'})
        result = self.run_pipeline(event='manual', cycle_id='network-error', admitter=admit)
        self.assertEqual(result['status'], 'partial')
        self.assertTrue(result['terminal'])
        self.assertTrue(result['production_accepted'])
        self.assertEqual(result['research_item_failures'], [
            {'key': 'failed-paper', 'status': 'blocked', 'reason': 'unknown_request',
             'phase': 'inference', 'code': 'network_error'}])
        saved = store.checked_yaml(self.root, result['receipt_path'])
        self.assertEqual(saved['research_item_failures'], result['research_item_failures'])
        replay = self.run_pipeline(event='manual', cycle_id='network-error', admitter=admit)
        self.assertEqual(replay['status'], 'partial')
        self.assertTrue(replay['cached'])
        self.researcher.assert_called_once()
        self.insight.assert_called_once()
        admit.assert_called_once()

    def test_partial_research_still_requires_successful_insight(self):
        self.update({'admission': {'enabled': True}})
        self.researcher.return_value = {'status': 'partial', 'summary_paths': ['summary.md'],
            'items': [{'key': 'healthy', 'status': 'summarized'},
                      {'key': 'failed-paper', 'status': 'blocked', 'reason': 'unknown_request'}]}
        self.insight.return_value = {'status': 'failed'}
        admit = Mock()
        result = self.run_pipeline(event='manual', cycle_id='failed-insight', admitter=admit)
        self.assertEqual(result['status'], 'insight_incomplete')
        self.assertFalse(result['production_accepted'])
        self.assertEqual(result['research_item_failures'][0]['key'], 'failed-paper')
        self.insight.assert_called_once()
        admit.assert_not_called()

    def test_insight_error_code_and_phase_are_saved_without_raw_provider_values(self):
        for cycle_id, code, expected in (
                ('known-insight', 'response_stream_disconnected', 'response_stream_disconnected'),
                ('private-insight', 'SECRET_PROVIDER_ERROR', None)):
            self.insight.return_value = {'status': 'failed', 'reason': 'codex_turn_failed',
                'failure_phase': 'generation', 'failure_code': code, 'model_request_count': 4,
                'gateway_observation': {'code': 'monthly_request_limit', 'http_status': 429,
                                        'request_id': 'SECRET_EXTERNAL_ID', 'raw': 'SECRET_BODY'}}
            result = self.run_pipeline(event='manual', cycle_id=cycle_id)
            self.assertEqual(result['status'], 'insight_incomplete')
            self.assertFalse(result['production_accepted'])
            persisted = store.checked_yaml(self.root, result['receipt_path'])
            self.assertEqual(persisted['stages']['insight']['failure_phase'], 'generation')
            self.assertEqual(persisted['stages']['insight'].get('failure_code'), expected)
            self.assertEqual(persisted['stages']['insight']['gateway_observation'],
                             {'phase': 'reservation', 'code': 'monthly_request_limit', 'http_status': 429})
            self.assertNotIn('SECRET_', repr(persisted))

    def test_sdk_or_authorization_failure_stops_before_spending_research_calls(self):
        self.health.side_effect = store.OfflineError('SDK not ready')
        result = self.run_pipeline(event='manual', cycle_id='not-ready')
        self.assertEqual(result['status'], 'failed')
        self.assertEqual(result['failed_stage'], 'health')
        self.assertFalse(result['terminal'])
        self.researcher.assert_not_called()
        self.insight.assert_not_called()
        collected = self.run_pipeline(event='manual', operation='collect', cycle_id='collect-only')
        self.assertEqual(collected['status'], 'collected')
        self.assertEqual(collected['model_calls'], 0)
        self.assertEqual(self.health.call_count, 1)

    def test_deployment_start_marker_prevents_historical_startup_and_explicit_catchup_uses_oldest_slot(self):
        self.update({'automation': {'enabled': True, 'activated_at': '2026-10-01T00:00:00+08:00'}})
        self.now = datetime.fromisoformat('2026-11-09T09:00:00+08:00')
        marker = self.root / 'config/local/deployment-started-at.json'
        marker.write_text(json.dumps({'started_at': '2026-11-08T12:00:00+08:00'}))
        result = self.run_pipeline()
        self.assertEqual(result['cycle_id'], 'agent_memory-20261109-0900')
        marker.write_text(json.dumps({'started_at': '2026-11-09T12:00:00+08:00'}))
        future = self.run_pipeline()
        self.assertEqual(future['reason'], 'no_due_slot')
        marker.unlink()
        historical = self.run_pipeline(event='manual', operation='catchup')
        self.assertEqual(historical['cycle_id'], 'agent_memory-20261026-0900')
        self.assertEqual(self.insight.call_args.kwargs, {'retry_failed': True})


class RealStageIntegration(unittest.TestCase):
    def test_real_collect_research_and_sdk_harness_replay_fictional_full_text(self):
        self.run_real_stages()

    def test_context_limit_from_provider_does_not_block_publishing(self):
        self.run_real_stages(skip_oversized=True)

    def test_partial_model_fields_and_advisory_reviews_survive_publication(self):
        self.run_real_stages(advisory_feedback=True)

    def test_unconfirmed_request_does_not_block_verified_subset_transfer(self):
        self.run_real_stages(unknown_request=True)

    def run_real_stages(self, skip_oversized=False, advisory_feedback=False, unknown_request=False):
        import cycle
        import harness
        import research
        import publish
        import test_research_entry as fixtures
        from test_codex_harness import RecordingBackend
        fixture = fixtures.ResearchEntry('test_collection_to_detailed_reviewed_summaries_and_idempotent_resume')
        fixture.setUp()
        self.addCleanup(fixture.doCleanups)
        root = fixture.root
        if advisory_feedback:
            def imperfect_research(result):
                result.clear()
                result['claims'] = [
                    {'text': '缺少引用的研究判断', 'evidence_ids': ['A999']},
                    {'text': '已引用但依据不足的研究判断', 'evidence_ids': ['A1']},
                ]

            def advisory_research_review(result):
                result.update(decision='reject', coverage_acknowledged=False, checks=[
                    {'claim_index': 1, 'verdict': 'unsupported', 'evidence_ids': ['A1']},
                ])

            fixture.client.research_mutator = imperfect_research
            fixture.client.review_mutator = advisory_research_review
        if skip_oversized or unknown_request:
            infer = fixture.client.infer

            def reject_oversized_paper(model, instructions, input_text, **limits):
                result = infer(model, instructions, input_text, **limits)
                if json.loads(input_text)['metadata']['source'] == 'arXiv':
                    if unknown_request:
                        raise membership.MembershipError('network_error')
                    raise membership.MembershipError('context_length_exceeded', 400)
                return result

            fixture.client.infer = reject_oversized_paper
        # This source fixture does not emulate attention providers, so its
        # explicit system policy leaves the optional attention ranking off.
        system = workbench._read(workbench.REPOSITORY / workbench.SYSTEM_CONFIG)
        system['research'].pop('selection', None)
        # Most cases exercise historical SDK v3; the partial run uses current v7.
        if not unknown_request:
            system['insight'].setdefault('prompts', {})['version'] = 'codex-insight-v3'
        else:
            self.assertEqual(system['insight']['prompts']['version'], harness.NARRATIVE_ADVISORY_PROMPT_VERSION)
        (root / workbench.SYSTEM_CONFIG).write_bytes(workbench._yaml(system))
        workbench.initialize(root, adopt_existing=True)
        if unknown_request:
            value = workbench._read(root / workbench.LOCAL_CONFIG)
            value = workbench.merge_config(value, {'admission': {'enabled': True}})
            workbench._write(root / workbench.LOCAL_CONFIG, workbench._yaml(value))
        version = research.batch.ADVISORY_PROMPT if advisory_feedback else research.SUMMARY_PROMPT_VERSION
        with tempfile.TemporaryDirectory(prefix='researchdesk-integration-sdk-') as outside, \
                patch.object(research, 'SUMMARY_PROMPT_VERSION', version):
            if unknown_request:
                from test_insight_admission import LiveFixtureBackend
                quote = {'source_id': 'R1', 'quote': 'This fictional public article explains source retrieval and memory boundaries.'}
                scripts = {
                    'generation': {'report': {'claims': [
                        {'section': '导读', 'title': '记忆证据的核对',
                         'text': '有原文的观点', 'citations': [quote]},
                        {'section': '方法与机制', 'text': '无原文的观点',
                         'citations': [dict(quote, quote='Missing original evidence')]},
                    ]}, 'insights': [{'title': '有原文的洞察', 'body': '有原文的洞察',
                                     'citations': [quote]}], 'topics': []},
                    'review': {'report_quality': 'complete', 'quality_issues': [], 'checks': [
                        {'location': 'report.claims[0]', 'citation_index': 0, 'evidence_status': 'supported'},
                        {'location': 'report.claims[1]', 'citation_index': 0, 'evidence_status': 'unsupported'},
                        {'location': 'insights[0]', 'citation_index': 0, 'evidence_status': 'supported'},
                    ]},
                }
                backend = LiveFixtureBackend(scripts=scripts, observed={'generation': system['insight']['models']['generation'],
                                                     'review': system['insight']['models']['review']})
            else:
                backend = RecordingBackend()
            if advisory_feedback:
                backend.scripts = {
                    'generation': {'report': {'body': '正文可读', 'source_ids': None},
                        'insights': [{'body': '有待核查的结论', 'source_ids': ['R1']}]},
                    'review': {'decision': 'reject', 'issues': [
                        {'location': 'insights[0]', 'evidence_status': 'unsupported', 'reason': '材料未支持该结论'},
                    ]},
                }
            dependencies = {
                'collector': lambda root, path, identity: cycle.collect_originals(
                    root, path, identity, fetcher=fixture.fetcher),
                'researcher': lambda root, path, identity, profile: research.run(
                    root, path, identity, client=fixture.client, profile=profile),
                'insight_runner': lambda root, path, identity: harness.run(
                    root, path, identity, backend=backend, state_root=Path(outside)),
                'health_checker': lambda root, config: {'membership_authorized': True, 'model_calls': 0},
            }
            result = automatic.run(root, event='manual', cycle_id='first', **dependencies)
            self.assertEqual(result['status'], 'partial' if unknown_request else 'complete', result)
            if unknown_request:
                self.assertTrue(result['production_accepted'])
                self.assertEqual(result['research_item_failures'][0]['code'], 'network_error')
            self.assertEqual(result['collection_count'], 2)
            summary_count, research_calls = (1, 3) if skip_oversized or unknown_request else (2, 4)
            self.assertEqual(result['summary_count'], summary_count)
            self.assertEqual(len(fixture.client.calls), research_calls)
            if skip_oversized:
                self.assertEqual(result['stages']['research']['skipped_papers'], 1)
                self.assertEqual(result['research_reserved_calls'], 3)
                self.assertEqual(result['research_completed_calls'], 2)
            self.assertEqual(len(backend.calls), 2)
            context = store.checked_yaml(root, result['context_path'])
            accepted = store.checked_yaml(root, 'reports/test/agent_memory/codex-insight/first/accepted.yaml')
            self.assertIn(context['topics_path'], accepted['input_hashes'])
            self.assertEqual(accepted['review_policy'], harness.ADVISORY_REVIEW)
            cached = automatic.run(root, event='manual', cycle_id='first', **dependencies)
            self.assertTrue(cached['cached'])
            self.assertEqual(len(fixture.client.calls), research_calls)
            self.assertEqual(len(backend.calls), 2)
            fixture.member.assert_not_called()
            fixture.writer.assert_not_called()
            with tempfile.TemporaryDirectory(prefix='researchdesk-integration-artifact-') as transfer:
                artifact = Path(transfer) / 'artifact'
                publisher = (Path(transfer) / 'publisher').resolve()
                publisher.mkdir()
                exported = publish.export(root, artifact, 'agent_memory', 'first', 'a' * 40)
                applied = publish.apply(publisher, artifact)
                self.assertEqual(applied['saved_files'], exported['exported_files'])
                self.assertTrue((publisher / 'collection/agent_memory/first/manifest.yaml').is_file())
                self.assertTrue((publisher / 'insights/test/agent_memory/first/report.md').is_file())
                if advisory_feedback:
                    for path in (publisher / 'summary/agent_memory').rglob('*.md'):
                        summary = path.read_text()
                        self.assertIn('review_status: advisory', summary)
                        self.assertIn('缺少引用的研究判断\n\n> 证据提示：没有可定位的证据', summary)
                        self.assertIn('已引用但依据不足的研究判断\n\n> 证据提示：审阅指出所引证据未支持该结论', summary)
                    insight_text = '\n'.join(path.read_text() for path in
                        (publisher / 'insights/test/agent_memory/first').rglob('*.md'))
                    self.assertIn('正文可读', insight_text)
                    self.assertIn('材料未支持该结论', insight_text)
                if unknown_request:
                    import insight_admission
                    self.assertTrue(applied['production_accepted'])
                    formal = insight_admission.read_fixed(publisher, 'agent_memory', 'first')
                    current = [source for source in formal['bundle']['sources'] if source['role'] == 'current']
                    self.assertEqual(len(current), 1)
                    proof = store.checked_yaml(publisher, 'reports/test/agent_memory/codex-insight/first/accepted.yaml')
                    self.assertEqual(proof['evidence_gate'], harness.ORIGINAL_QUOTES_WARN_GATE)
                    formal_report = next((publisher / 'insights/agent_memory').rglob('*.md')).read_text()
                    self.assertIn('有原文的观点', formal_report)
                    self.assertIn('无原文的观点', formal_report)
                    self.assertIn('证据提示', formal_report)
                    self.assertNotIn('/' + result['research_item_failures'][0]['key'] + '/', current[0]['original_path'])
                self.assertFalse((publisher / 'config').exists())
                self.assertEqual(len(fixture.client.calls), research_calls)
                self.assertEqual(len(backend.calls), 2)


if __name__ == '__main__':
    unittest.main()
