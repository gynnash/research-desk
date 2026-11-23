"""New scheduler transfers use existing source/review proofs, never a model."""

from copy import deepcopy
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import harness
import note_paths as notes
import offline as store
import publish
import test_codex_harness as codex_fixtures
import test_research_entry as research_fixtures


class ScheduledPublication(unittest.TestCase):
    def setUp(self):
        fixture = research_fixtures.ResearchEntry('test_collection_to_detailed_reviewed_summaries_and_idempotent_resume')
        fixture.setUp()
        self.addCleanup(fixture.doCleanups)
        self.fixture, self.root = fixture, fixture.root
        self.temporary = tempfile.TemporaryDirectory(prefix='researchdesk-publish-test-')
        self.addCleanup(self.temporary.cleanup)
        outside = Path(self.temporary.name).resolve()
        self.artifact, self.publisher, self.state = outside / 'artifact', outside / 'publisher', outside / 'runtime'
        self.publisher.mkdir()
        fixture.collect()
        self.result = fixture.run_research()
        config = yaml.safe_load((ROOT / 'config/examples/codex-insight.yaml').read_text())
        config['prompts']['version'] = harness.ADVISORY_PROMPT_VERSION
        config['models'] = {'generation': 'fixture-generator', 'review': 'fixture-independent-reviewer'}
        self.config = config
        path = self.root / 'config/codex-insight.yaml'
        path.write_text(yaml.safe_dump(config, allow_unicode=True, sort_keys=False))
        self.context = {
            'schema_version': 1, 'topic': 'agent_memory', 'cycle_id': 'first',
            'config_fingerprint': 'b' * 64,
            'topics_path': 'config/research_topics.yaml',
            'topics_yaml_text': (self.root / 'config/research_topics.yaml').read_text(),
            'research_config_path': 'config/cycles/default.yaml',
            'research_config_yaml_text': fixture.config_path.read_text(),
            'insight_config': {key: value for key, value in config.items() if key != 'runtime'},
        }
        for name in ('topics', 'research_config'):
            self.context[name + '_sha256'] = store.digest(self.context[name + '_yaml_text'].encode())
        self.save_context()
        generated = codex_fixtures.candidate()
        generated['insights'][0]['source_ids'] = ['R99']
        backend = codex_fixtures.RecordingBackend(scripts={'generation': generated,
            'review': {'decision': 'reject', 'issues': [{'location': 'insights[0]',
                'evidence_status': 'unsupported', 'reason': '该原文没有提供支撑。'}]}})
        result = harness.run(self.root, path, 'first', backend=backend,
                             state_root=self.state)
        self.assertEqual(result['status'], 'complete')
        self.calls = len(fixture.client.calls)
        self.base = 'a' * 40

    def save_context(self):
        relative = 'reports/test/agent_memory/automation/first/context.yaml'
        target = self.root / relative
        for path in (target, Path(str(target) + '.sha256')):
            if path.exists():
                path.unlink()
        store.save_yaml(self.root, relative, self.context)

    def export(self):
        return publish.export(self.root, self.artifact, 'agent_memory', 'first', self.base)

    def snapshot(self, root):
        return {path.relative_to(root).as_posix(): path.read_bytes()
                for path in root.rglob('*') if path.is_file()}

    def assert_no_new_calls(self):
        self.assertEqual(len(self.fixture.client.calls), self.calls)
        self.fixture.member.assert_not_called()

    def test_roundtrip_is_create_only_and_private_configuration_stays_out(self):
        private = self.root / 'reports/test/agent_memory/codex-requests/first/private.yaml'
        private.parent.mkdir(parents=True)
        private.write_text('Private request accounting must stay local.\n')
        diagnostic = ('reports/test/agent_memory/research-batches/first/items/'
                      'fixture/request-diagnostics/review-0.yaml')
        safe_value = {'reservation_id': 'fixture:review:0', 'phase': 'inference',
                      'code': 'stream_interrupted'}
        store.save_yaml(self.root, diagnostic, safe_value)
        result = self.export()
        self.assertGreater(result['exported_files'], 20)
        manifest = json.loads((self.artifact / 'manifest.json').read_text())
        self.assertTrue(any(path.startswith('collection/') for path in manifest['files']))
        self.assertTrue(any(path.startswith('summary/') for path in manifest['files']))
        self.assertFalse(any(path.startswith('config/') or 'codex-requests' in path for path in manifest['files']))
        saved = publish.apply(self.publisher, self.artifact)
        self.assertEqual(saved['saved_files'], result['exported_files'])
        self.assertEqual(store.checked_yaml(self.publisher, diagnostic), safe_value)
        report = (self.publisher / 'insights/test/agent_memory/first/report.md').read_text()
        self.assertIn('所引证据未支持该结论', report)
        self.assertIn('观察1', report)
        self.assertFalse((self.publisher / 'config').exists())
        before = self.snapshot(self.publisher)
        self.assertEqual(publish.apply(self.publisher, self.artifact)['saved_files'], 0)
        self.assertEqual(self.snapshot(self.publisher), before)
        self.assert_no_new_calls()

    def test_truncated_cycle_exports_reviewed_summaries_without_insight_approval(self):
        # Keep only the results present before an Insight request was denied.
        for directory in ('insights/test/agent_memory/first', 'articles/test/agent_memory/first',
                          'reports/test/agent_memory/codex-insight/first'):
            path = self.root / directory
            if path.is_dir():
                shutil.rmtree(path)
        relative = 'reports/test/agent_memory/automation/first/receipt.yaml'
        truncated = {'schema_version': 1, 'topic': 'agent_memory', 'cycle_id': 'first',
                     'status': 'truncated', 'reason': 'weekly_request_limit', 'terminal': True,
                     'writing_started': False, 'production_accepted': False}
        store.save_yaml(self.root, relative, truncated)
        result = self.export()
        self.assertFalse(result['production_accepted'])
        manifest = json.loads((self.artifact / 'manifest.json').read_text())['files']
        self.assertTrue(set(self.result['summary_paths']).issubset(manifest))
        self.assertTrue(any(path.startswith('collection/') for path in manifest))
        self.assertFalse(any(path.startswith(('insights/', 'articles/')) for path in manifest))
        self.assertEqual(publish.apply(self.publisher, self.artifact)['saved_files'],
                         result['exported_files'])
        self.assertEqual(store.checked_yaml(self.publisher, relative), truncated)
        self.assert_no_new_calls()

    def test_named_summaries_are_staged_and_pushed_to_a_local_origin(self):
        def git(*args):
            return subprocess.run(['git', *args], cwd=self.publisher, check=True,
                                  capture_output=True, text=True).stdout.strip()

        remote = self.publisher.parent / 'origin.git'
        git('init', '--bare', str(remote))
        git('init', '-b', 'main')
        git('-c', 'user.name=Offline fixture', '-c', 'user.email=fixture@example.org',
            'commit', '--allow-empty', '-m', 'Initial offline publisher')
        self.base = git('rev-parse', 'HEAD')
        git('remote', 'add', 'origin', str(remote))
        self.export()
        self.assertTrue(publish.apply(self.publisher, self.artifact, push=True)['pushed'])
        paths = git('--git-dir=' + str(remote), 'ls-tree', '-rz', '--name-only', 'refs/heads/main').split('\0')
        self.assertTrue(set(self.result['summary_paths']).issubset(paths))
        self.assertTrue(all('~' in path and not path.isascii() for path in self.result['summary_paths']))
        self.assert_no_new_calls()

    def test_replaying_sealed_transfer_does_not_restore_a_deleted_original(self):
        relative = 'reports/test/agent_memory/automation/first/receipt.yaml'
        store.save_yaml(self.root, relative, {'schema_version': 1, 'topic': 'agent_memory',
            'cycle_id': 'first', 'status': 'complete', 'terminal': True, 'production_accepted': False})
        self.export()
        self.assertGreater(publish.apply(self.publisher, self.artifact)['saved_files'], 0)
        original = next((self.publisher / 'collection/agent_memory/first').rglob('original.md'))
        original.unlink()
        before = self.snapshot(self.publisher)
        self.assertEqual(publish.apply(self.publisher, self.artifact)['saved_files'], 0)
        self.assertEqual(self.snapshot(self.publisher), before)
        self.assertFalse(original.exists())
        self.assert_no_new_calls()

    def test_unrelated_historical_evidence_is_never_opened_during_export(self):
        unrelated = self.root / 'summary/agent_memory/unrelated/old.md'
        unrelated.parent.mkdir(parents=True)
        unrelated.symlink_to(self.root / 'removed-old-original.md')
        self.export()
        result = publish.apply(self.publisher, self.artifact)
        self.assertGreater(result['saved_files'], 0)
        self.assertTrue(unrelated.is_symlink())
        self.assertFalse(unrelated.exists())
        self.assertFalse((self.publisher / unrelated.relative_to(self.root)).exists())
        self.assert_no_new_calls()

    def test_human_note_conflict_stops_all_writes(self):
        self.export()
        path = self.publisher / self.result['summary_paths'][0]
        path.parent.mkdir(parents=True)
        path.write_text('# My annotation remains untouched.\n')
        before = self.snapshot(self.publisher)
        with self.assertRaisesRegex(publish.PublishError, 'conflict'):
            publish.apply(self.publisher, self.artifact)
        self.assertEqual(self.snapshot(self.publisher), before)
        self.assert_no_new_calls()

    def test_changed_original_or_unbound_article_cannot_be_resigned_into_a_pass(self):
        self.export()
        manifest_path = self.artifact / 'manifest.json'
        manifest = json.loads(manifest_path.read_text())
        path = 'insights/test/agent_memory/first/report.md'
        target = self.artifact / 'payload' / path
        target.write_text(target.read_text() + '\nUnsupported additional claim.\n')
        manifest['files'][path] = hashlib.sha256(target.read_bytes()).hexdigest()
        manifest_path.write_text(json.dumps(manifest))
        with self.assertRaises(store.OfflineError):
            publish.apply(self.publisher, self.artifact)
        self.assertEqual(self.snapshot(self.publisher), {})
        self.assert_no_new_calls()

    def test_forged_review_pass_and_changed_candidate_are_rejected(self):
        base = 'reports/test/agent_memory/codex-insight/first/'
        path = self.root / (base + 'review.yaml')
        value = yaml.safe_load(path.read_text())
        value['candidate_sha256'] = '0' * 64
        path.write_text(yaml.safe_dump(value))
        Path(str(path) + '.sha256').write_text(hashlib.sha256(path.read_bytes()).hexdigest())
        with self.assertRaises(store.OfflineError):
            self.export()
        self.assertFalse(self.artifact.exists())
        self.assert_no_new_calls()

    def test_private_path_or_cross_cycle_payload_never_reaches_the_repository(self):
        self.export()
        manifest_path = self.artifact / 'manifest.json'
        manifest = json.loads(manifest_path.read_text())
        original = deepcopy(manifest)
        for path in ('config/local/workbench.yaml',
                     'reports/test/agent_memory/codex-requests/first/events/000001.yaml',
                     'summary/agent_memory/another-cycle/manual.md',
                     'summary/agent_memory/有标题~another-cycle/有观点~manual.md',
                     '../outside.md'):
            with self.subTest(path=path):
                manifest = deepcopy(original)
                manifest['files'][path] = '0' * 64
                manifest_path.write_text(json.dumps(manifest))
                with self.assertRaises(publish.PublishError):
                    publish.apply(self.publisher, self.artifact)
                self.assertEqual(self.snapshot(self.publisher), {})
        self.assert_no_new_calls()

    def test_technical_prose_can_include_public_example_paths(self):
        relative = 'summary/agent_memory/first/example.md'
        publish._guard(b'The documented example uses /home/agent/.cache/memory.', relative,
                       self.root, execution_root=self.root)
        with self.assertRaisesRegex(publish.PublishError, 'private_host_path_in_transfer'):
            publish._guard(('The host path is ' + str(self.root / 'config/local')).encode(),
                           relative, self.root, execution_root=self.root)

    def test_base_change_and_existing_staged_changes_stop_before_writes(self):
        self.export()
        (self.publisher / '.git').mkdir()
        with mock.patch.object(publish, '_git', return_value='b' * 40), mock.patch.object(
                publish, '_ancestor', return_value=False):
            with self.assertRaisesRegex(publish.PublishError, 'main_history_changed'):
                publish.apply(self.publisher, self.artifact, push=True)
        with mock.patch.object(publish, '_git', side_effect=[self.base, 'README.md']):
            with self.assertRaisesRegex(publish.PublishError, 'staged_changes'):
                publish.apply(self.publisher, self.artifact, push=True)
        self.assertEqual(self.snapshot(self.publisher), {})
        self.assert_no_new_calls()

    def test_normal_main_advance_is_allowed_but_actual_human_changes_are_preserved(self):
        def git(*arguments):
            return subprocess.run(['git', *arguments], cwd=self.publisher, check=True,
                                  capture_output=True, text=True).stdout.strip()
        git('init', '-b', 'main')
        git('config', 'user.name', 'Offline fixture')
        git('config', 'user.email', 'fixture@example.org')
        readme = self.publisher / 'README.md'
        readme.write_text('# Original public framework\n')
        git('add', 'README.md')
        git('commit', '-m', 'Initial fictional framework')
        self.base = git('rev-parse', 'HEAD')
        self.export()
        readme.write_text('# Unrelated documentation update\n')
        git('add', 'README.md')
        git('commit', '-m', 'Update only README while research runs')
        head = git('rev-parse', 'HEAD')
        result = publish.apply(self.publisher, self.artifact)
        self.assertGreater(result['saved_files'], 0)
        self.assertEqual(git('rev-parse', 'HEAD'), head, 'verification does not rewrite Git history')
        self.assertEqual(readme.read_text(), '# Unrelated documentation update\n')
        note = self.publisher / self.result['summary_paths'][0]
        note.write_text(note.read_text() + '\nMy newer manual annotation.\n')
        before = self.snapshot(self.publisher)
        with self.assertRaisesRegex(publish.PublishError, 'conflict'):
            publish.apply(self.publisher, self.artifact)
        self.assertEqual(self.snapshot(self.publisher), before)
        self.assert_no_new_calls()


class AutomaticPublishIntegration(unittest.TestCase):
    def test_two_real_offline_rounds_restore_history_snapshots_on_the_publisher(self):
        import automatic
        import cycle
        import research
        import workbench
        fixture = research_fixtures.ResearchEntry('test_collection_to_detailed_reviewed_summaries_and_idempotent_resume')
        fixture.setUp()
        self.addCleanup(fixture.doCleanups)
        root = fixture.root
        system = workbench._read(workbench.REPOSITORY / workbench.SYSTEM_CONFIG)
        system['research'].pop('selection', None)
        system['insight']['prompts']['version'] = harness.ADVISORY_PROMPT_VERSION
        (root / workbench.SYSTEM_CONFIG).write_bytes(workbench._yaml(system))
        workbench.initialize(root, adopt_existing=True)

        class NextRoundSources:
            def fetch(self, url):
                # Entirely fictional URLs/IDs keep real cross-cycle URL dedup
                # enabled while the next batch genuinely contains new records.
                substitutions = [('2610.01234', '2610.05678'),
                                 ('fixture-memory', 'fixture-memory-next')]
                original = url
                for old, new in substitutions:
                    original = original.replace(new, old)
                result = dict(fixture.fetcher.fetch(original))
                for field in ('text', 'url', 'requested_url'):
                    if isinstance(result.get(field), str):
                        for old, new in substitutions:
                            result[field] = result[field].replace(old, new)
                if 'text' in result:
                    result['sha256'] = store.digest(result['text'].encode())
                return result

            def fetch_pdf(self, url):
                raise AssertionError('The fictional HTML is complete')

        with tempfile.TemporaryDirectory(prefix='researchdesk-roundtrip-integration-') as temporary:
            outside = Path(temporary).resolve()
            publisher = outside / 'publisher'
            publisher.mkdir()
            backend = codex_fixtures.RecordingBackend()
            def dependencies(fetcher):
                return {
                    'collector': lambda root, path, identity: cycle.collect_originals(
                        root, path, identity, fetcher=fetcher),
                    'researcher': lambda root, path, identity, profile: research.run(
                        root, path, identity, client=fixture.client, profile=profile),
                    'insight_runner': lambda root, path, identity: harness.run(
                        root, path, identity, backend=backend, state_root=outside / 'runtime'),
                    'health_checker': lambda root, effective: {'ready': True},
                }
            first = automatic.run(root, event='manual', cycle_id='auto-first',
                                  publisher_context={'base_commit': 'a' * 40},
                                  **dependencies(fixture.fetcher))
            self.assertEqual(first['status'], 'complete', first)
            artifact_one = outside / 'artifact-one'
            publish.export(root, artifact_one, 'agent_memory', 'auto-first', 'a' * 40)
            publish.apply(publisher, artifact_one)
            self.assertFalse((publisher / 'config').exists())
            second = automatic.run(root, event='manual', cycle_id='auto-second',
                                   publisher_context={'base_commit': 'b' * 40},
                                   **dependencies(NextRoundSources()))
            self.assertEqual(second['status'], 'complete', second)
            accepted = store.checked_yaml(root,
                'reports/test/agent_memory/codex-insight/auto-second/accepted.yaml')
            history = [path for path in accepted['input_hashes']
                       if (notes.summary_ids(path) or ())[:2] == ('agent_memory', 'auto-first')]
            self.assertTrue(history)
            # Exercise explicit old snapshot references too: only the public
            # first-round context in Git can restore this ignored host file.
            old_context = store.checked_yaml(root, first['context_path'])
            old_topics = old_context['topics_path']
            accepted['input_hashes'][old_topics] = old_context['topics_sha256']
            receipt = root / 'reports/test/agent_memory/codex-insight/auto-second/accepted.yaml'
            receipt.write_text(yaml.safe_dump(accepted, allow_unicode=True, sort_keys=True))
            Path(str(receipt) + '.sha256').write_text(store.digest(receipt.read_bytes()))
            calls = len(fixture.client.calls), len(backend.calls)
            artifact_two = outside / 'artifact-two'
            publish.export(root, artifact_two, 'agent_memory', 'auto-second', 'c' * 40)
            manifest = json.loads((artifact_two / 'manifest.json').read_text())
            self.assertEqual(manifest['base_commit'], 'c' * 40,
                             'a same-cycle save retry may use the latest main commit')
            self.assertEqual(store.checked_yaml(root, second['context_path'])['base_commit'], 'b' * 40)
            historical = publisher / first['context_path']
            original_context = historical.read_bytes()
            changed_context = original_context + b'\nchanged: true\n'
            historical.write_bytes(changed_context)
            # A new output cannot claim a reference to a changed input proof.
            with self.assertRaises(store.OfflineError):
                publish.apply(publisher, artifact_two)
            historical.write_bytes(original_context)
            publish.apply(publisher, artifact_two)
            self.assertFalse((publisher / 'config').exists())
            self.assertEqual((len(fixture.client.calls), len(backend.calls)), calls)
            current = [path for path in manifest['files']
                       if (notes.summary_ids(path) or ())[:2] == ('agent_memory', 'auto-second')]
            self.assertTrue(current)
            self.assertTrue(all((publisher / path).is_file() for path in history + current))
            # Once sealed, retry is a no-op even if an earlier input changes.
            historical.write_bytes(changed_context)
            self.assertEqual(publish.apply(publisher, artifact_two)['saved_files'], 0)
            self.assertEqual(historical.read_bytes(), changed_context)
            fixture.member.assert_not_called()
            fixture.writer.assert_not_called()


if __name__ == '__main__':
    unittest.main()
