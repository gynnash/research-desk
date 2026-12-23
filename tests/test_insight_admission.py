"""Formal SDK Insight admission uses fictional sources and no network or models."""

import copy
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
from unittest.mock import patch

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import harness
import insight_admission as admission
import offline as store
import test_codex_harness as codex_fixtures
import test_research_entry as research_fixtures


class LiveFixtureBackend(codex_fixtures.RecordingBackend):
    """Shape of a live SDK response; all execution remains an in-memory stub."""
    name = 'codex'

    def preflight(self):
        return {'live_ready': True, 'offline_ready': True, 'backend': self.name}


def prepare_cycle(testcase, admit=True, scripts=None, *, evidence_gated=False,
                  narrative_gated=False, narrative_revision=False, narrative_warning=False,
                  narrative_missing_checks=False, completeness_advisory=False):
    """Reusable complete portable proofs without an initialized real workspace."""
    temporary = tempfile.TemporaryDirectory(prefix='researchdesk-admission-fixtures-')
    testcase.addCleanup(temporary.cleanup)
    external = Path(temporary.name).resolve()
    seed = external / 'seed'
    (seed / 'config/cycles').mkdir(parents=True)
    system = yaml.safe_load((ROOT / 'config/system.yaml').read_text())
    (seed / 'config/cycles/default.yaml').write_text(yaml.safe_dump(system['research']))
    shutil.copyfile(ROOT / 'config/legacy_sources.yaml', seed / 'config/legacy_sources.yaml')
    fixture = research_fixtures.ResearchEntry('test_collection_to_detailed_reviewed_summaries_and_idempotent_resume')
    with patch.object(research_fixtures.fixtures, 'REPOSITORY', seed):
        fixture.setUp()
    testcase.addCleanup(fixture.doCleanups)
    fixture.collect()
    fixture.run_research()
    config = yaml.safe_load((ROOT / 'config/examples/codex-insight.yaml').read_text())
    config['prompts']['version'] = harness.ADVISORY_PROMPT_VERSION
    config['models'] = {'generation': 'fixture-generator', 'review': 'fixture-independent-reviewer'}
    if evidence_gated or narrative_gated or narrative_warning:
        config['prompts']['version'] = (harness.NARRATIVE_WARN_PROMPT_VERSION if narrative_warning
                                       else harness.NARRATIVE_GATED_PROMPT_VERSION if narrative_gated
                                       else harness.EVIDENCE_GATED_PROMPT_VERSION)
        bundle = admission.inputs.prepare_codex_bundle(fixture.root, 'agent_memory', 'first',
                                                        evidence_gated=True)
        first = bundle['sources'][0]
        quote = ' '.join(first['original_quote_blocks'][0].split())[:75]
        valid = {'source_id': first['id'], 'quote': quote}
        invalid = {'source_id': first['id'], 'quote': 'synthetic text not present in the original'}
        def reviewed(location):
            return {'location': location, 'citation_index': 0, 'evidence_status': 'supported'}
        scripts = {'generation': {'report': {'body': '不受验证的旁路正文', 'claims': [
                {'text': '应保留观点', 'citations': [invalid, valid]},
                {'text': '应删除观点', 'citations': [invalid]}]},
            'insights': [{'body': '证据保留的洞察', 'citations': [valid]}],
            'topics': [{'angle': '无独立证据判定的选题', 'citations': [valid]}]},
            'review': {'checks': [reviewed('report.claims[0]'), reviewed('insights[0]')]}}
        if narrative_gated or narrative_warning:
            scripts = {'generation': {'report': {'body': '不受验证的旁路正文', 'claims': [
                {'section': '导读', 'title': '从原始记录理解记忆检索',
                 'text': '这份资料讨论了如何保存记录并再次利用。', 'citations': [valid]},
                {'section': '方法与机制', 'text': '作者以原始记录作为记忆利用的依据。',
                 'citations': [valid]},
                {'section': '适用边界', 'text': '这些方法的效果仍需在具体任务中核对。',
                 'citations': [valid]}]},
                'insights': [{'title': '原始记录应能被找回',
                              'body': '作者讨论保存记录。\n\n据此推测，检索路径影响记录能否用于后续任务。',
                              'citations': [valid]}], 'topics': []},
                'review': {'report_quality': 'complete', 'quality_issues': [], 'checks': [
                    reviewed('report.claims[0]'), reviewed('report.claims[1]'),
                    reviewed('report.claims[2]'), reviewed('insights[0]')]}}
            if narrative_warning:
                scripts['generation']['report']['claims'][1]['citations'] = [invalid, valid]
                scripts['generation']['report']['claims'][2]['citations'] = []
                scripts['generation']['insights'][0]['citations'] = [invalid]
                scripts['generation']['topics'] = [
                    {'angle': '怎样进一步核对未获支持的记忆机制？', 'citations': []}]
                scripts['review'] = {'report_quality': 'complete', 'quality_issues': [], 'checks': [
                    reviewed('report.claims[0]'),
                    {'location': 'report.claims[1]', 'citation_index': 0,
                     'evidence_status': 'unsupported'},
                    {'location': 'report.claims[1]', 'citation_index': 1,
                     'evidence_status': 'supported'},
                    {'location': 'insights[0]', 'citation_index': 0,
                     'evidence_status': 'unsupported'}]}
                if narrative_missing_checks:
                    scripts['review'].pop('checks')
            if narrative_revision:
                revised = copy.deepcopy(scripts['generation'])
                scripts['generation']['report']['claims'].pop(1)
                scripts['review'] = {'report_quality': 'incomplete',
                    'quality_issues': ['缺少解释记忆利用机制的段落。'],
                    'checks': [reviewed('report.claims[0]'),
                               reviewed('report.claims[1]'), reviewed('insights[0]')]}
                scripts['revision'] = revised
                scripts['review_revision'] = {'report_quality': 'complete',
                    'quality_issues': [], 'checks': [reviewed('report.claims[0]'),
                    reviewed('report.claims[1]'), reviewed('report.claims[2]'),
                    reviewed('insights[0]')]}
    if completeness_advisory:
        if not narrative_warning:
            raise ValueError('use the warning fixture for advisory completeness')
        config['prompts']['version'] = harness.NARRATIVE_ADVISORY_PROMPT_VERSION
        scripts['review']['report_quality'] = 'incomplete'
        scripts['review']['quality_issues'] = ['缺少对关键机制的完整比较。']
    (fixture.root / 'config/codex-insight.yaml').write_text(yaml.safe_dump(config))
    backend = LiveFixtureBackend(scripts=scripts,
        observed={'generation': 'fixture-generator', 'review': 'fixture-independent-reviewer'})
    result = harness.run(fixture.root, 'config/codex-insight.yaml', 'first', backend=backend,
                         state_root=external / 'runtime')
    testcase.assertEqual(result['status'], 'complete')
    if admit:
        admission.admit(fixture.root, 'agent_memory', 'first')
    return fixture, backend


class OriginalQuoteAdmission(unittest.TestCase):
    def test_warning_only_insight_without_review_checks_still_admits(self):
        fixture, backend = prepare_cycle(self, narrative_warning=True,
                                         narrative_missing_checks=True)
        receipt = admission.read_fixed(fixture.root, 'agent_memory', 'first')
        report_path = next(path for path in receipt['output_hashes'] if path.startswith('insights/'))
        report = (fixture.root / report_path).read_text()
        self.assertIn('未获独立审阅确认', report)
        self.assertIn('作者以原始记录作为记忆利用的依据', report)
        self.assertEqual(backend.calls, [('start', 'generation'), ('start', 'review')])

    def test_warning_only_insight_preserves_unsupported_prose_through_publish(self):
        self._warning_only_insight_preserves_unsupported_prose_through_publish()

    def test_advisory_completeness_admits_without_revision_and_replays(self):
        self._warning_only_insight_preserves_unsupported_prose_through_publish(completeness_advisory=True)

    def _warning_only_insight_preserves_unsupported_prose_through_publish(self, completeness_advisory=False):
        fixture, backend = prepare_cycle(self, narrative_warning=True,
                                         completeness_advisory=completeness_advisory)
        calls = list(backend.calls)
        self.assertEqual(calls, [('start', 'generation'), ('start', 'review')])
        receipt = admission.read_fixed(fixture.root, 'agent_memory', 'first')
        report_path = next(path for path in receipt['output_hashes'] if path.startswith('insights/'))
        report = (fixture.root / report_path).read_text()
        for phrase in ('这份资料讨论了如何保存记录并再次利用',
                       '作者以原始记录作为记忆利用的依据',
                       '这些方法的效果仍需在具体任务中核对',
                       '检索路径影响记录能否用于后续任务', '证据提示'):
            self.assertIn(phrase, report)
        topic_path = next(path for path in receipt['output_hashes'] if path.startswith('articles/'))
        topic = (fixture.root / topic_path).read_text()
        self.assertIn('怎样进一步核对未获支持的记忆机制', topic)
        self.assertIn('证据提示', topic)
        import confirmation_inputs
        preview_source, _ = confirmation_inputs._trusted_cycle(
            fixture.root, 'agent_memory', 'first', fixed_sdk=True)
        self.assertTrue(preview_source['candidate']['topics'][0]['evidence_warnings'])

        topic_rel, research_rel = 'config/research_topics.yaml', 'config/cycles/default.yaml'
        topic_text = (fixture.root / topic_rel).read_text()
        research_text = (fixture.root / research_rel).read_text()
        insight_config = yaml.safe_load((fixture.root / 'config/codex-insight.yaml').read_text())
        store.save_yaml(fixture.root, 'reports/test/agent_memory/automation/first/context.yaml', {
            'schema_version': 1, 'topic': 'agent_memory', 'cycle_id': 'first',
            'topics_path': topic_rel, 'topics_yaml_text': topic_text,
            'topics_sha256': store.digest(topic_text.encode()),
            'research_config_path': research_rel, 'research_config_yaml_text': research_text,
            'research_config_sha256': store.digest(research_text.encode()),
            'insight_config': {key: value for key, value in insight_config.items() if key != 'runtime'}})
        import publish
        with tempfile.TemporaryDirectory() as temporary:
            published = Path(temporary) / 'published'
            published.mkdir()
            artifact = Path(temporary) / 'result'
            self.assertTrue(publish.export(fixture.root, artifact, 'agent_memory', 'first', '8' * 40)[
                'production_accepted'])
            self.assertTrue(publish.apply(published, artifact)['production_accepted'])
            published_receipt = admission.read_fixed(published, 'agent_memory', 'first')
            self.assertEqual(published_receipt['output_hashes'], receipt['output_hashes'])
            published_report = (published / report_path).read_text()
            self.assertIn('证据提示', published_report)
            if completeness_advisory:
                self.assertIn('缺少对关键机制的完整比较', published_report)
                self.assertIn('检索路径影响记录能否用于后续任务', published_report)
        self.assertEqual(backend.calls, calls)

    def test_revised_narrative_insight_survives_formal_admission_replay(self):
        fixture, backend = prepare_cycle(self, narrative_gated=True, narrative_revision=True)
        self.assertEqual(backend.calls, [('start', 'generation'), ('start', 'review'),
                                         ('continue_turn', 'revision'),
                                         ('start', 'review_revision')])
        receipt = admission.read_fixed(fixture.root, 'agent_memory', 'first')
        report_path = next(path for path in receipt['output_hashes'] if path.startswith('insights/'))
        report = (fixture.root / report_path).read_text()
        self.assertIn('## 方法怎样运作', report)
        self.assertEqual(admission.load(fixture.root, 'agent_memory', 'first')['output_hashes'],
                         receipt['output_hashes'])

    def test_narrative_insight_survives_formal_admission_and_publish_replay(self):
        fixture, backend = prepare_cycle(self, narrative_gated=True)
        calls = list(backend.calls)
        receipt = admission.read_fixed(fixture.root, 'agent_memory', 'first')
        report_path = next(path for path in receipt['output_hashes'] if path.startswith('insights/'))
        report = (fixture.root / report_path).read_text()
        self.assertIn('# 从原始记录理解记忆检索', report)
        self.assertIn('## 先看主要结论', report)
        self.assertIn('## 方法怎样运作', report)
        self.assertIn('## 研究洞察：原始记录应能被找回', report)
        self.assertIn('## 原文依据', report)
        self.assertLess(report.index('## 方法怎样运作'), report.index('## 原文依据'))
        self.assertNotIn('不受验证的旁路正文', report)
        self.assertEqual(admission.load(fixture.root, 'agent_memory', 'first')['output_hashes'],
                         receipt['output_hashes'])

        topic_rel, research_rel = 'config/research_topics.yaml', 'config/cycles/default.yaml'
        topic_text = (fixture.root / topic_rel).read_text()
        research_text = (fixture.root / research_rel).read_text()
        insight_config = yaml.safe_load((fixture.root / 'config/codex-insight.yaml').read_text())
        store.save_yaml(fixture.root, 'reports/test/agent_memory/automation/first/context.yaml', {
            'schema_version': 1, 'topic': 'agent_memory', 'cycle_id': 'first',
            'topics_path': topic_rel, 'topics_yaml_text': topic_text,
            'topics_sha256': store.digest(topic_text.encode()),
            'research_config_path': research_rel, 'research_config_yaml_text': research_text,
            'research_config_sha256': store.digest(research_text.encode()),
            'insight_config': {key: value for key, value in insight_config.items() if key != 'runtime'}})
        import publish
        with tempfile.TemporaryDirectory() as temporary:
            published = Path(temporary) / 'published'
            published.mkdir()
            artifact = Path(temporary) / 'result'
            self.assertTrue(publish.export(fixture.root, artifact, 'agent_memory', 'first', '8' * 40)[
                'production_accepted'])
            self.assertTrue(publish.apply(published, artifact)['production_accepted'])
            self.assertEqual(admission.read_fixed(published, 'agent_memory', 'first')['output_hashes'],
                             receipt['output_hashes'])
        self.assertEqual(backend.calls, calls)

    def test_verified_insight_round_trips_through_new_formal_admission(self):
        fixture, backend = prepare_cycle(self, evidence_gated=True)
        before = list(backend.calls)
        receipt = admission.read_fixed(fixture.root, 'agent_memory', 'first')
        formal = '\n'.join((fixture.root / path).read_text() for path in receipt['output_hashes'])
        self.assertIn('应保留观点', formal)
        self.assertNotIn('应删除观点', formal)
        self.assertNotIn('不受验证的旁路正文', formal)
        self.assertNotIn('无独立证据判定的选题', formal)
        self.assertNotIn('synthetic text', formal)
        self.assertTrue(all(path.startswith('insights/') for path in receipt['output_hashes']))
        self.assertEqual(admission.load(fixture.root, 'agent_memory', 'first')['output_hashes'],
                         receipt['output_hashes'])
        topic_rel = 'config/research_topics.yaml'
        research_rel = 'config/cycles/default.yaml'
        topic_text = (fixture.root / topic_rel).read_text()
        research_text = (fixture.root / research_rel).read_text()
        insight_config = yaml.safe_load((fixture.root / 'config/codex-insight.yaml').read_text())
        relative = 'reports/test/agent_memory/automation/first/context.yaml'
        store.save_yaml(fixture.root, relative, {'schema_version': 1, 'topic': 'agent_memory',
            'cycle_id': 'first', 'topics_path': topic_rel, 'topics_yaml_text': topic_text,
            'topics_sha256': store.digest(topic_text.encode()), 'research_config_path': research_rel,
            'research_config_yaml_text': research_text, 'research_config_sha256': store.digest(research_text.encode()),
            'insight_config': {key: value for key, value in insight_config.items() if key != 'runtime'}})
        import publish
        with tempfile.TemporaryDirectory() as tmp:
            temporary = Path(tmp).resolve()
            published = temporary / 'published'
            published.mkdir()
            artifact = temporary / 'result'
            self.assertTrue(publish.export(fixture.root, artifact, 'agent_memory', 'first', '8' * 40)[
                'production_accepted'])
            self.assertTrue(publish.apply(published, artifact)['production_accepted'])
            self.assertEqual(admission.read_fixed(published, 'agent_memory', 'first')['output_hashes'],
                             receipt['output_hashes'])
        self.assertEqual(backend.calls, before)


class InsightAdmission(unittest.TestCase):
    def setUp(self):
        generated = codex_fixtures.candidate()
        generated['topics'][0]['source_ids'] = ['R99']
        self.fixture, self.backend = prepare_cycle(self, admit=False, scripts={
            'generation': generated, 'review': {'decision': 'reject', 'issues': [
                {'location': 'topics[0]', 'evidence_status': 'unsupported', 'reason': '未验证该判断'}]}})
        self.root = self.fixture.root
        self.calls = (len(self.fixture.client.calls), list(self.backend.calls))

    def sdk_receipt(self):
        return store.checked_yaml(self.root, 'reports/test/agent_memory/codex-insight/first/accepted.yaml')

    def replace_sdk_receipt(self, value):
        relative = 'reports/test/agent_memory/codex-insight/first/accepted.yaml'
        for name in (relative, relative + '.sha256'):
            (self.root / name).unlink()
        store.save_yaml(self.root, relative, value)

    def assert_no_new_calls(self):
        self.assertEqual((len(self.fixture.client.calls), self.backend.calls), self.calls)
        self.fixture.member.assert_not_called()

    def test_readable_formal_report_topics_and_idempotent_load(self):
        original_test = (self.root / 'insights/test/agent_memory/first/report.md').read_bytes()
        with patch.object(admission.note_paths, 'save_date', return_value='2026-12-23'):
            result = admission.admit(self.root, 'agent_memory', 'first')
        self.assertEqual(result['status'], 'accepted')
        with patch.object(admission.note_paths, 'save_date', return_value='2026-12-24'):
            value = admission.load(self.root, 'agent_memory', 'first')
        self.assertEqual(value['saved_on'], '2026-12-23')
        self.assertEqual(value['mode'], admission.MODE)
        self.assertEqual(value['models']['review'], 'fixture-independent-reviewer')
        self.assertEqual(value['path_scheme'], admission.PATH_SCHEME)
        report_path = 'insights/agent_memory/%s_观察0~first/写入与使用之间.md' % value['saved_on']
        self.assertIn(report_path, result['outputs'])
        report = (self.root / report_path).read_text()
        self.assertNotIn('> TEST', report)
        self.assertIn('## 参考资料', report)
        topic_path = self.root / 'articles/agent_memory/first-topic-1.md'
        topic = store.frontmatter(topic_path)
        self.assertEqual(topic['id'], 'formal-topic-agent_memory-first-1')
        self.assertEqual(topic['kind'], 'topic_proposal')
        self.assertTrue(topic['approval_required'])
        self.assertFalse(topic['writing_started'])
        self.assertFalse(topic['publish_authorized'])
        self.assertEqual(topic['evidence_ids'], [])
        self.assertEqual(topic['review_status'], 'advisory')
        self.assertIn('所引证据未支持该结论', topic_path.read_text())
        self.assertTrue(all(source['original_text'] for source in value['bundle']['sources']))
        stored = admission._checked(self.root, admission.base_path('agent_memory', 'first') + '/plan.yaml')
        self.assertNotIn('original_text', stored['bundle']['sources'][0])
        self.assertEqual((self.root / 'insights/test/agent_memory/first/report.md').read_bytes(), original_test)
        self.assertTrue(admission.admit(self.root, 'agent_memory', 'first')['cached'])
        self.assert_no_new_calls()

    def test_interrupted_legacy_plan_keeps_its_original_paths(self):
        plan_path = admission.base_path('agent_memory', 'first') + '/plan.yaml'
        legacy_plan = admission._plan(self.root, 'agent_memory', 'first', path_scheme=None)
        admission.legacy._save(self.root, plan_path, legacy_plan)
        before = (self.root / plan_path).read_bytes()
        report_path = 'insights/agent_memory/first/report.md'
        self.assertIn(report_path, admission.admit(self.root, 'agent_memory', 'first')['outputs'])
        self.assertIn(report_path, admission.load(self.root, 'agent_memory', 'first')['output_hashes'])
        self.assertEqual((self.root / plan_path).read_bytes(), before)
        self.assert_no_new_calls()

    def test_clean_checkout_without_private_configuration_verifies_and_does_not_write(self):
        admission.admit(self.root, 'agent_memory', 'first')
        shutil.rmtree(self.root / 'config')
        before = {path.relative_to(self.root): path.read_bytes()
                  for path in self.root.rglob('*') if path.is_file()}
        value = admission.load(self.root, 'agent_memory', 'first')
        self.assertEqual(value['candidate']['topics'][0]['title'], '记忆写下后怎样用起来？')
        self.assertFalse((self.root / 'config').exists())
        after = {path.relative_to(self.root): path.read_bytes()
                 for path in self.root.rglob('*') if path.is_file()}
        self.assertEqual(before, after)
        self.assert_no_new_calls()

    def test_human_conflict_is_checked_before_any_formal_write(self):
        target = self.root / 'articles/agent_memory/first-topic-1.md'
        target.parent.mkdir(parents=True)
        target.write_text('# 人工笔记，不可覆盖\n')
        with self.assertRaisesRegex(store.OfflineError, '人工修改'):
            admission.admit(self.root, 'agent_memory', 'first')
        self.assertEqual(target.read_text(), '# 人工笔记，不可覆盖\n')
        self.assertFalse((self.root / 'insights/agent_memory').exists())
        self.assertFalse((self.root / 'reports/agent_memory').exists())
        self.assert_no_new_calls()

    def test_parent_file_conflict_is_checked_before_any_formal_write(self):
        target = self.root / 'articles/agent_memory'
        target.write_text('人工保存的同名文件，不可覆盖。\n')
        with self.assertRaisesRegex(store.OfflineError, '父目录已有人工文件'):
            admission.admit(self.root, 'agent_memory', 'first')
        self.assertEqual(target.read_text(), '人工保存的同名文件，不可覆盖。\n')
        self.assertFalse((self.root / 'insights/agent_memory').exists())
        self.assertFalse((self.root / 'reports/agent_memory').exists())
        self.assert_no_new_calls()

    def test_simulation_cannot_be_admitted_even_when_all_hashes_match(self):
        receipt = self.sdk_receipt()
        receipt['simulation'] = True
        self.replace_sdk_receipt(receipt)
        with self.assertRaisesRegex(store.OfflineError, '真实后端'):
            admission.admit(self.root, 'agent_memory', 'first')
        self.assertFalse((self.root / 'reports/agent_memory').exists())
        self.assert_no_new_calls()

    def test_other_backends_cannot_claim_a_formal_codex_admission(self):
        original = self.sdk_receipt()
        for backend in ('codex_mock', 'mock_codex', 'other_backend'):
            with self.subTest(backend=backend):
                receipt = copy.deepcopy(original)
                receipt['backend'] = backend
                self.replace_sdk_receipt(receipt)
                with self.assertRaisesRegex(store.OfflineError, '真实后端'):
                    admission.admit(self.root, 'agent_memory', 'first')
        self.assert_no_new_calls()

    def test_same_actual_model_is_not_independent(self):
        receipt = self.sdk_receipt()
        for role in ('generation', 'review'):
            receipt['models'][role]['observed_model'] = 'same-model'
        self.replace_sdk_receipt(receipt)
        with self.assertRaisesRegex(store.OfflineError, '相同模型'):
            admission.admit(self.root, 'agent_memory', 'first')
        self.assert_no_new_calls()

    def test_candidate_or_review_change_cannot_be_promoted(self):
        path = self.root / 'reports/test/agent_memory/codex-insight/first/candidate.yaml'
        path.write_text(path.read_text() + '\nunsupported_fact: changed\n')
        with self.assertRaisesRegex(store.OfflineError, '发生变化'):
            admission.admit(self.root, 'agent_memory', 'first')
        self.assert_no_new_calls()

    def test_original_change_and_formal_note_change_are_detected_without_overwrite(self):
        admission.admit(self.root, 'agent_memory', 'first')
        value = admission.load(self.root, 'agent_memory', 'first')
        original = self.root / value['bundle']['sources'][0]['original_path']
        before = original.read_text()
        original.write_text(before + '\n人工补充。\n')
        with self.assertRaises(store.OfflineError):
            admission.load(self.root, 'agent_memory', 'first')
        original.write_text(before)
        formal = self.root / next(path for path in value['output_hashes'] if path.startswith('insights/'))
        formal.write_text(formal.read_text() + '\n我的研究笔记。\n')
        with self.assertRaisesRegex(store.OfflineError, '发生变化'):
            admission.admit(self.root, 'agent_memory', 'first')
        self.assertIn('我的研究笔记', formal.read_text())
        self.assert_no_new_calls()

    def test_cached_admission_stays_fixed_after_original_removal(self):
        result = admission.admit(self.root, 'agent_memory', 'first')
        fixed = admission.read_fixed(self.root, 'agent_memory', 'first')
        output = {path: (self.root / path).read_bytes() for path in result['outputs']}
        source = self.root / fixed['bundle']['sources'][0]['original_path']
        source.unlink()
        cached = admission.admit(self.root, 'agent_memory', 'first')
        self.assertTrue(cached['cached'])
        self.assertEqual(admission.read_fixed(self.root, 'agent_memory', 'first'), fixed)
        self.assertFalse(source.exists())
        self.assertEqual({path: (self.root / path).read_bytes() for path in output}, output)
        self.assert_no_new_calls()

    def test_current_topic_config_change_does_not_rewrite_historical_input(self):
        admission.admit(self.root, 'agent_memory', 'first')
        path = self.root / 'config/research_topics.yaml'
        path.write_text('schema_version: 1\ntopics: {}\n')
        value = admission.load(self.root, 'agent_memory', 'first')
        self.assertTrue(value['configuration_snapshots'])
        self.assertEqual(path.read_text(), 'schema_version: 1\ntopics: {}\n')
        self.assert_no_new_calls()

    def test_interrupted_plan_or_final_marker_write_resumes_without_model_calls(self):
        original_create = admission.legacy._create
        failures = {'plan': False, 'accepted': False}

        def interrupt_before_marker(root, relative, text):
            for name in failures:
                if relative.endswith('/' + name + '.yaml.sha256') and not failures[name]:
                    failures[name] = True
                    raise OSError('Synthetic interruption before SHA marker')
            return original_create(root, relative, text)

        with patch.object(admission.legacy, '_create', side_effect=interrupt_before_marker):
            with self.assertRaises(OSError):
                admission.admit(self.root, 'agent_memory', 'first')
            with self.assertRaises(OSError):
                admission.admit(self.root, 'agent_memory', 'first')
            self.assertEqual(admission.admit(self.root, 'agent_memory', 'first')['status'], 'accepted')
        self.assertEqual(admission.load(self.root, 'agent_memory', 'first')['mode'], admission.MODE)
        self.assert_no_new_calls()


if __name__ == '__main__':
    unittest.main()
