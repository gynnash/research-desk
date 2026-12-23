"""Loopback-only gateway tests with fictional in-memory upstream streams."""

from copy import deepcopy
import http.client
import io
import json
from pathlib import Path
import sys
import tempfile
import threading
import unittest
from unittest import mock

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import batch as shared
import codex_gateway as gateway
import membership
import offline as store


STREAM = (b'event: response.output_item.done\r\n'
          b'data: {"type":"response.output_item.done","item":{"type":"function_call","name":"read_file"}}\r\n\r\n'
          b'data: {"type":"response.completed","response":{"status":"completed","model":"actual-fixture-model",'
          b'"usage":{"input_tokens":10,"output_tokens":5,"total_tokens":15},"output":[]}}\n\n')


class Response(io.BytesIO):
    status = 200

    def getheader(self, name):
        return 'fixture-turn-state' if name == 'x-codex-turn-state' else None

    def read1(self, size=-1):
        return self.read(min(17, size))


class Client:
    def __init__(self):
        self.calls = []
        self.failure = None

    def forward_responses(self, payload, headers=None):
        self.calls.append((deepcopy(payload), dict(headers or {})))
        if self.failure:
            raise self.failure
        return Response(STREAM)


class LocalServer:
    """Exercise the real handler without requesting a sandbox socket bind."""
    def __init__(self, address, handler):
        if address != ('127.0.0.1', 0):
            raise AssertionError('Only a loopback random port is permitted')
        self.server_port = 12345
        self.closed = threading.Event()

    def serve_forever(self):
        self.closed.wait()

    def shutdown(self):
        self.closed.set()

    def server_close(self):
        pass


class LocalSocket:
    def __init__(self, raw):
        self.input = io.BytesIO(raw)
        self.output = io.BytesIO()

    def makefile(self, mode, *args):
        return self.input

    def sendall(self, data):
        self.output.write(data)

    def settimeout(self, value):
        pass


class CodexGateway(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory(prefix='researchdesk-gateway-test-')
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name).resolve()
        (self.root / 'config').mkdir()
        (self.root / 'config/membership_budget.yaml').write_text(yaml.safe_dump({
            'schema_version': 1, 'backend': 'chatgpt_plan', 'month_max_calls': 100}))
        self.client = Client()
        self.server_patch = mock.patch.object(gateway, 'ThreadingHTTPServer', LocalServer)
        self.server_patch.start()
        self.addCleanup(self.server_patch.stop)

    def make_gateway(self, **kwargs):
        return gateway.MembershipGateway(self.root, 'agent_memory', 'fixture-cycle',
            'fixture-task', ['fixture-model'], client=self.client, **kwargs)

    def request(self, bridge, payload=None, *, path='/v1/responses', method='POST', headers=None, raw=None):
        body = (json.dumps(payload or {'model': 'fixture-model', 'store': False,
                                      'stream': True, 'input': []}).encode() if raw is None else raw)
        given = {'Content-Type': 'application/json', 'Authorization': 'Bearer ' + bridge.token,
                 'Originator': 'codex_sdk', 'User-Agent': 'fixture-codex/1', 'Content-Length': str(len(body))}
        given.update(headers or {})
        wire = ('%s %s HTTP/1.1\r\n' % (method, path) + ''.join(
            '%s: %s\r\n' % item for item in given.items()) + '\r\n').encode() + body
        socket = LocalSocket(wire)
        bridge._handler_class()(socket, ('127.0.0.1', 12345), bridge._server)
        response = http.client.HTTPResponse(LocalSocket(socket.output.getvalue()))
        response.begin()
        return response.status, dict(response.getheaders()), response.read()

    def test_budget_rejection_is_distinguished_and_does_not_reserve_or_forward(self):
        for monthly, expected in ((True, 'monthly_request_limit'),
                                  (False, 'task_request_limit')):
            mocked = (100, 100) if monthly else (0, 100)
            with self.subTest(monthly=monthly), mock.patch.object(
                    shared, 'monthly_budget', return_value=mocked), self.make_gateway(
                    max_requests=0) as bridge:
                status, _, _ = self.request(bridge)
                self.assertEqual(status, 429)
                self.assertEqual(bridge.failure_observation('fixture-task'),
                                 {'phase': 'reservation', 'code': expected, 'http_status': 429})
                self.assertIsNone(bridge.failure_observation('unrelated-task'))
                self.assertEqual(bridge.request_count('fixture-task'), 0)
                self.assertEqual(self.client.calls, [])
                # Separate fake case, not a rejection on a retried live task.
                path = self.root / bridge._failure_path()
                path.unlink()
                path.with_suffix('.yaml.sha256').unlink()

    def test_scheduled_gateway_shares_the_last_slot_and_keeps_monthly_ledger_separate(self):
        import weekly_budget as weekly
        slot = '20261123-0900'
        cycle = 'agent_memory-' + slot
        other = 'world-model-' + slot
        weekly.bind(self.root, slot, [('agent_memory', cycle), ('world-model', other)])
        with shared.global_budget_lock(self.root):
            for i in range(weekly.LIMIT - 1):
                weekly.reserve(self.root, 'world-model', other, 'research', 'fixture-%s' % i)
        config = {'backend': 'chatgpt_plan', 'budget': {'month_max_calls': 100}}
        with gateway.MembershipGateway(self.root, 'agent_memory', cycle, 'slot-task',
                    ['fixture-model'], client=self.client) as bridge:
            self.assertEqual(self.request(bridge)[0], 200)
            status, _, body = self.request(bridge)
            self.assertEqual(status, 429)
            self.assertIn(b'weekly_request_limit', body)
            self.assertEqual(bridge.failure_observation('slot-task')['code'], weekly.CODE)
            self.assertEqual(len(self.client.calls), 1)
            self.assertEqual(bridge.request_count('slot-task'), 1)
            self.assertEqual(shared.monthly_budget(self.root, config), (0, 100))
            self.assertEqual(weekly.snapshot(self.root, 'agent_memory', cycle)['reserved_calls'], weekly.LIMIT)

    def test_upstream_failure_records_local_request_id_without_raw_exception(self):
        self.client.failure = RuntimeError('SECRET_UPSTREAM_BODY')
        with self.make_gateway() as bridge:
            status, _, body = self.request(bridge)
            self.assertEqual(status, 502)
            event = next(gateway._request_events(self.root))
            recorded = bridge.failure_observation('fixture-task')
            self.assertEqual(recorded, {'phase': 'upstream', 'code': 'upstream_unavailable',
                'request_id': event['request_id'], 'http_status': 502})
            self.assertNotIn('SECRET_', (self.root / bridge._failure_path()).read_text())
            self.assertNotIn(b'SECRET_', body)

    def test_stream_native_tool_payload_and_identity_pass_through_without_oauth(self):
        payload = {'model': 'fixture-model', 'store': False, 'stream': True,
                   'input': [{'type': 'function_call_output', 'call_id': 'fixture', 'output': 'file text'}],
                   'tools': [{'type': 'function', 'name': 'read_file', 'parameters': {'type': 'object'}}]}
        with self.make_gateway() as bridge:
            token = bridge.token
            status, headers, body = self.request(bridge, payload)
            self.assertEqual((status, body), (200, STREAM))
            self.assertEqual(headers['x-codex-turn-state'], 'fixture-turn-state')
            self.assertEqual(self.client.calls[0][0], payload)
            self.assertEqual(self.client.calls[0][1], {'Originator': 'codex_sdk', 'User-Agent': 'fixture-codex/1'})
            self.assertNotIn('Authorization', self.client.calls[0][1])
            self.assertEqual(bridge.request_count('fixture-task'), 1)
            self.assertEqual(bridge.observed_model('fixture-task'), 'actual-fixture-model')
        self.assertNotEqual(token, bridge.token)
        observations = list((self.root / 'reports/test').glob('*/codex-requests/*/observations/*.yaml'))
        self.assertEqual(len(observations), 1)
        metadata = store.checked_yaml(self.root, observations[0].relative_to(self.root))
        self.assertEqual(metadata['usage']['total_tokens'], 15)
        self.assertNotIn('output', metadata)

    def test_lazy_client_uses_configured_profile_and_legacy_default_without_reading_credentials(self):
        configured = self.root.parent / (self.root.name + '-private-profile')
        runtime = {'schema_version': 1, 'environment': 'local',
            'runner': {'directory': str(self.root.parent / 'fixture-runner'),
                       'labels': ['researchdesk'], 'name': 'fixture'},
            'membership': {'profile': str(configured)},
            'python': {'venv': str(self.root.parent / 'fixture-runtime-venv')}}
        path = self.root / 'config/runtime.yaml'
        for settings, expected in ((None, membership.DEFAULT_PROFILE),
                                   (runtime, configured)):
            with self.subTest(profile=expected), mock.patch.object(
                    membership, 'MembershipClient', return_value=self.client) as client:
                if settings is not None:
                    path.write_text(yaml.safe_dump(settings))
                with gateway.MembershipGateway(self.root, 'agent_memory', 'fixture-cycle',
                        'fixture-task', ['fixture-model']) as bridge:
                    self.assertEqual(self.request(bridge)[0], 200)
                client.assert_called_once_with(expected, self.root)
        self.assertFalse(configured.exists(), 'profile selection must not copy or create credentials')

    def test_invalid_explicit_profile_does_not_fall_back_to_another_account(self):
        path = self.root / 'config/runtime.yaml'
        path.write_text(yaml.safe_dump({'schema_version': 1, 'membership': {'profile': 'relative'}}))
        with mock.patch.object(membership, 'MembershipClient') as client:
            with gateway.MembershipGateway(self.root, 'agent_memory', 'fixture-cycle',
                    'fixture-task', ['fixture-model']) as bridge:
                self.assertEqual(self.request(bridge)[0], 502)
            client.assert_not_called()

    def test_route_auth_model_storage_streaming_and_encoding_checks_do_not_spend(self):
        with self.make_gateway() as bridge:
            for options in (
                {'path': '/v1/models'}, {'path': '/v1/responses?url=https://example.org'},
                {'method': 'GET'}, {'headers': {'Authorization': 'Bearer invalid'}},
                {'payload': {'model': 'other-model', 'store': False, 'stream': True}},
                {'payload': {'model': 'fixture-model', 'store': True, 'stream': True}},
                {'payload': {'model': 'fixture-model', 'store': False, 'stream': False}},
                {'headers': {'Content-Encoding': 'gzip'}},
                {'headers': {'Transfer-Encoding': 'chunked'}},
                {'raw': b'{"model":"other","model":"fixture-model","store":false,"stream":true}'},
            ):
                with self.subTest(options=options):
                    status, _, body = self.request(bridge, **options)
                    self.assertIn(status, (400, 401, 404, 405))
                    self.assertNotIn(bridge.token.encode(), body)
            self.assertEqual(bridge.request_count('fixture-task'), 0)
        self.assertEqual(self.client.calls, [])

    def test_each_retry_reserves_a_request_and_task_cap_survives_gateway_restart(self):
        with self.make_gateway(max_requests=2) as bridge:
            self.assertEqual(self.request(bridge)[0], 200)
            self.assertEqual(self.request(bridge)[0], 200)
            self.assertEqual(self.request(bridge)[0], 429)
        with self.make_gateway(max_requests=2) as restarted:
            self.assertEqual(self.request(restarted)[0], 429)
            self.assertEqual(restarted.request_count('fixture-task'), 2)
        self.assertEqual(len(self.client.calls), 2)

    def test_read_only_inspection_gateway_cannot_forward_or_reserve(self):
        with self.make_gateway(max_requests=0) as bridge:
            self.assertEqual(self.request(bridge)[0], 429)
            self.assertEqual(bridge.request_count('fixture-task'), 0)
        self.assertEqual(self.client.calls, [])

    def test_cycle_and_stage_limits_include_prior_research_and_failed_sdk_attempts(self):
        topic, cycle_id = 'agent_memory', 'fixture-cycle'
        store.save_yaml(self.root, 'reports/test/%s/cycles/%s/manifest.yaml' % (topic, cycle_id), {
            'schema_version': 1, 'mode': 'research_cycle_test', 'backend': 'chatgpt_plan',
            'topic': topic, 'cycle_id': cycle_id, 'config': {'budget': {
                'max_calls_per_cycle': 4, 'research_max_calls': 2, 'insight_max_calls': 2}}})
        research = 'reports/test/%s/research-batches/%s' % (topic, cycle_id)
        store.save_yaml(self.root, research + '/manifest.yaml', {
            'backend': 'chatgpt_plan', 'topic': topic, 'batch_id': cycle_id,
            'created_at': shared.now(), 'budget': {'month_max_calls': 100}})
        # A cycle spanning months retains its own prior reservations even
        # though those calls no longer consume the current monthly budget.
        for number in (1, 2):
            store.save_yaml(self.root, research + '/events/%06d.yaml' % number,
                {'type': 'call_reserved', 'month': '2000-01'})
        self.client.failure = OSError('fixture-known-network-failure')
        with self.make_gateway() as first:
            self.assertEqual(self.request(first)[0], 502)
        self.client.failure = None
        # A new phase/retry task gets a fresh task allowance, but not a fresh
        # Insight or whole-cycle allowance.
        with gateway.MembershipGateway(self.root, topic, cycle_id, 'review-attempt-2',
                ['fixture-model'], client=self.client) as second:
            self.assertEqual(self.request(second)[0], 200)
        with gateway.MembershipGateway(self.root, topic, cycle_id, 'third-task',
                ['fixture-model'], client=self.client) as blocked:
            self.assertEqual(self.request(blocked)[0], 429)
        self.assertEqual(shared.cycle_request_usage(self.root, topic, cycle_id),
                         {'research': 2, 'insight': 2, 'total': 4})
        with self.assertRaisesRegex(store.OfflineError, '本阶段或整轮'):
            shared.ensure_cycle_room(self.root, topic, cycle_id, 'research')
        self.assertEqual(len(self.client.calls), 2)

    def test_explicit_cycle_extension_preserves_research_proof_and_insight_limit(self):
        topic, cycle_id = 'agent_memory', 'fixture-cycle'
        cycle_manifest = f'reports/test/{topic}/cycles/{cycle_id}/manifest.yaml'
        research = f'reports/test/{topic}/research-batches/{cycle_id}'
        budget = {'max_calls_per_cycle': 16, 'research_max_calls': 12, 'insight_max_calls': 4}
        store.save_yaml(self.root, cycle_manifest, {
            'schema_version': 1, 'mode': 'research_cycle_test', 'backend': 'chatgpt_plan',
            'topic': topic, 'cycle_id': cycle_id, 'config': {'budget': budget}})
        config = {'backend': 'chatgpt_plan', 'topic': topic, 'budget': {
            'max_documents': 5, 'max_calls_per_item': 4, 'max_calls_per_batch': 12,
            'month_max_calls': 100}}
        store.save_yaml(self.root, research + '/manifest.yaml', {
            'backend': 'chatgpt_plan', 'topic': topic, 'batch_id': cycle_id,
            'created_at': shared.now(), 'budget': config['budget']})
        events = []
        month = shared.now()[:7]
        for index in range(12):
            store.append_event(self.root, research, events, {
                'type': 'call_reserved', 'month': month, 'key': f'paper-{index // 4}'})
        checkpoint = research + '/items/paper-0/checkpoints/research-0.yaml'
        store.save_yaml(self.root, checkpoint, {'result': {'text': 'Prior research'}})
        proof = {path: path.read_bytes() for path in (self.root / research).rglob('*.yaml*')}
        proof.update({self.root / name: (self.root / name).read_bytes()
                      for name in (cycle_manifest, cycle_manifest + '.sha256')})
        with self.assertRaises(store.OfflineError):
            shared.ensure_room(self.root, config, events, 'paper-3', 2, cycle_id)

        shared.extend_cycle_research_budget(self.root, topic, cycle_id, 100)
        shared.extend_cycle_research_budget(self.root, topic, cycle_id, 100)
        effective = shared.cycle_request_budget(self.root, topic, cycle_id)
        self.assertEqual({key: effective[key] for key in budget}, {
            'max_calls_per_cycle': 104, 'research_max_calls': 100, 'insight_max_calls': 4})
        for index in range(12, 20):
            key = f'paper-{index // 4}'
            shared.ensure_room(self.root, config, events, key, 1, cycle_id)
            store.append_event(self.root, research, events, {
                'type': 'call_reserved', 'month': month, 'key': key})
        with self.assertRaises(store.OfflineError):
            shared.ensure_room(self.root, config, events, 'paper-3', 1, cycle_id)
        with self.make_gateway(max_requests=5) as bridge:
            self.assertEqual([self.request(bridge)[0] for _ in range(5)], [200] * 4 + [429])
        self.assertEqual(shared.cycle_request_usage(self.root, topic, cycle_id),
                         {'research': 20, 'insight': 4, 'total': 24})
        self.assertEqual({path: path.read_bytes() for path in proof}, proof)

        extension = (self.root / 'reports/test' / topic / 'automation' / cycle_id /
                     'research-budget-extension.yaml')
        original_extension = extension.read_bytes()
        limits = dict.fromkeys((*budget, 'max_calls_per_item', 'insight_max_requests_per_task'), 100)
        shared.extend_cycle_model_budget(self.root, topic, cycle_id, limits)
        self.assertEqual(extension.read_bytes(), original_extension)
        self.assertEqual({path: path.read_bytes() for path in proof}, proof)
        self.assertEqual(shared.cycle_request_usage(self.root, topic, cycle_id),
                         {'research': 20, 'insight': 4, 'total': 24})
        shared.ensure_cycle_room(self.root, topic, cycle_id, 'insight', 76)
        with self.assertRaisesRegex(store.OfflineError, '本阶段或整轮'):
            shared.ensure_cycle_room(self.root, topic, cycle_id, 'insight', 77)

    def test_shared_monthly_limit_includes_archived_legacy_and_gateway_requests(self):
        month = shared.now()[:7]
        (self.root / 'config/research_state.yaml').write_text(yaml.safe_dump({
            'schema_version': 1, 'usage_months': {month: 98}}))
        old = 'reports/test/agent_memory/research-batches/old'
        store.save_yaml(self.root, old + '/manifest.yaml', {
            'backend': 'chatgpt_plan', 'created_at': shared.now(), 'budget': {'month_max_calls': 100}})
        store.save_yaml(self.root, old + '/events/000001.yaml', {'type': 'call_reserved', 'month': month})
        with self.make_gateway() as bridge:
            self.assertEqual(self.request(bridge)[0], 200)
            self.assertEqual(self.request(bridge)[0], 429)
        config = {'backend': 'chatgpt_plan', 'budget': {'month_max_calls': 100}}
        self.assertEqual(shared.monthly_budget(self.root, config), (100, 100))
        self.assertEqual(gateway.reserved_calls(self.root, month), 1)

    def test_upstream_failure_keeps_reservation_and_redacts_exception(self):
        self.client.failure = OSError('Bearer do-not-print-upstream-secret')
        with self.make_gateway(max_requests=1) as bridge:
            status, _, body = self.request(bridge)
            self.assertEqual(status, 502)
            self.assertNotIn(b'do-not-print', body)
            self.assertEqual(bridge.request_count('fixture-task'), 1)
            self.assertIsNone(bridge.observed_model('fixture-task'))
            self.assertEqual(self.request(bridge)[0], 429)
        self.assertEqual(len(self.client.calls), 1)

    def test_changed_request_ledger_does_not_silently_reset_usage(self):
        with self.make_gateway() as bridge:
            self.assertEqual(self.request(bridge)[0], 200)
        event = next((self.root / 'reports/test').glob('*/codex-requests/*/events/*.yaml'))
        event.write_text(event.read_text() + '\nchanged: true\n')
        with self.assertRaises(store.OfflineError):
            gateway.reserved_calls(self.root, shared.now()[:7])

    def test_optional_observation_failure_does_not_change_or_interrupt_stream(self):
        with self.make_gateway() as bridge:
            with mock.patch.object(bridge, '_observe', side_effect=OSError('diagnostics unavailable')):
                status, _, body = self.request(bridge)
            self.assertEqual((status, body), (200, STREAM))
            self.assertEqual(bridge.request_count('fixture-task'), 1)
            self.assertIsNone(bridge.observed_model('fixture-task'))


if __name__ == '__main__':
    unittest.main()
