"""Offline acceptance checks for the Codex Insight harness.

The fake backend returns completed task results, never calls a model, and keeps
its call log across retries so duplicate inference is observable.
"""

import copy
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import codex
import harness


def candidate(count=3):
    # Deliberately short: no prescribed headings, counterpoints, or source-count
    # matrix. Those are not prerequisites for an accurate, useful result.
    return {
        'outcome': 'ready',
        'report': {'title': '写入与使用之间',
                   'body': '作者将记忆更新与检索分开讨论。我们认为这值得分别验证。'},
        'insights': [{'title': '观察%s' % number,
                      'body': '这是限定于测试原文的研究线索。',
                      'source_ids': ['R1']} for number in range(count)],
        'topics': [{'title': '记忆写下后怎样用起来？', 'angle': '解释具体机制',
                    'audience': 'Agent 工程读者', 'source_ids': ['R1']}],
    }


class RecordingBackend:
    name = 'codex_mock'

    def __init__(self, scripts=None, inspected=None, observed=None):
        self.scripts = scripts or {
            'generation': candidate(),
            'review': {'decision': 'pass'},
        }
        self.inspected = inspected or {}
        self.observed = observed or {}
        self.calls = []
        self.tasks = {}
        self.handles = {}

    def preflight(self, *args, **kwargs):
        return {'ready': True, 'offline_ready': True, 'live_ready': False,
                'backend': self.name}

    def _result(self, task, value):
        wrapped = isinstance(value, dict) and '_status' in value
        status = value['_status'] if wrapped else 'completed'
        response = value.get('response') if wrapped else value
        handle = self.handles[task.task_id]
        return codex.TaskResult(
            status=status, thread_id=handle['thread_id'],
            turn_id=handle['turn_id'],
            final_response=(json.dumps(response, ensure_ascii=False)
                            if response is not None else None),
            requested_model=task.model, observed_model=self.observed.get(task.phase),
            usage=None, model_request_count=None,
            failure_class=(value.get('failure_class') if wrapped and 'failure_class' in value
                           else 'connection_lost' if status == 'blocked_unknown' else None),
            gateway_observation=value.get('gateway_observation') if wrapped else None,
            failure_code=value.get('failure_code') if wrapped else None,
        )

    def _execute(self, method, task, on_event=None, thread_id=None):
        self.calls.append((method, task.phase))
        handle = {'thread_id': thread_id or 'thread-' + task.phase,
                  'turn_id': 'turn-' + task.phase}
        self.handles[task.task_id] = handle
        self.tasks[(handle['thread_id'], handle['turn_id'])] = task
        if on_event:
            on_event(dict(type='turn/started', **handle))
        return self._result(task, self.scripts[task.phase])

    def start(self, task, on_event=None):
        return self._execute('start', task, on_event)

    def continue_turn(self, handle, task, on_event=None):
        return self._execute('continue_turn', task, on_event,
                             thread_id=handle['thread_id'])

    def inspect(self, handle):
        task = self.tasks[(handle['thread_id'], handle['turn_id'])]
        self.calls.append(('inspect', task.phase))
        return self._result(task, self.inspected.get(task.phase, self.scripts[task.phase]))

    def resume(self, handle):
        return self.inspect(handle)

    def interrupt(self, handle):
        task = self.tasks[(handle['thread_id'], handle['turn_id'])]
        self.calls.append(('interrupt', task.phase))
        return self._result(task, {'_status': 'interrupted'})


class CodexHarnessAcceptance(unittest.TestCase):
    cycle = 'memory-fixture-20300101'

    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        temporary = Path(self.temporary.name).resolve()
        self.root = temporary / 'repository'
        self.root.mkdir()
        self.state = temporary / 'runtime'
        self.config = self.root / 'config/codex.yaml'
        self.config.parent.mkdir()
        example = Path(__file__).resolve().parents[1] / 'config/examples/codex-insight.yaml'
        config = yaml.safe_load(example.read_text(encoding='utf-8'))
        config['prompts']['version'] = harness.ADVISORY_PROMPT_VERSION
        self.config.write_text(yaml.safe_dump(config), encoding='utf-8')
        (self.config.parent / 'research_topics.yaml').write_text(yaml.safe_dump({
            'schema_version': 1, 'topics': {'agent_memory': {
                'enabled': True, 'name': 'Agent Memory', 'description': '记忆研究',
                'scope': ['记忆写入与使用'], 'keywords': ['agent memory'],
            }},
        }), encoding='utf-8')
        sources, hashes = [], {}
        for identity, role in [('R1', 'current'), ('H1', 'history')]:
            cycle = self.cycle if role == 'current' else 'history-fixture'
            base = 'agent_memory/%s/%s' % (cycle, identity.lower())
            summary_path = 'summary/%s.md' % base
            original_path = 'collection/agent_memory/%s/items/%s/original.md' % (
                cycle, identity.lower())
            summary = '已审阅总结：作者分别讨论记忆写入与使用。'
            original = '# 记忆机制\n\n作者分别讨论记忆写入与使用。'
            for relative, text in [(summary_path, summary), (original_path, original)]:
                path = self.root / relative
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text, encoding='utf-8')
                hashes[relative] = hashlib.sha256(path.read_bytes()).hexdigest()
            sources.append({
                'id': identity, 'title': '测试原文 ' + identity,
                'url': 'https://example.org/' + identity,
                'source_id': identity.lower(), 'summary_path': summary_path,
                'original_path': original_path, 'summary_text': summary,
                'original_text': original, 'published_at': '2029-12-01',
                'research_date': '2030-01-01', 'role': role, 'coverage': 'full_text',
            })
        self.bundle = {'topic': 'agent_memory', 'cycle_id': self.cycle,
                       'sources': sources, 'input_hashes': hashes,
                       'history_note': '测试历史，不代表真实论文或趋势。'}
        def frozen_bundle(root, topic, cycle_id, **kwargs):
            bundle = copy.deepcopy(self.bundle)
            bundle['topic'], bundle['cycle_id'] = topic, cycle_id
            return bundle

        self.preparer = patch.object(harness, 'prepare_codex_bundle',
                                     side_effect=frozen_bundle)
        self.preparer.start()
        self.addCleanup(self.preparer.stop)

    def run_harness(self, backend, **kwargs):
        return harness.run(self.root, self.config, self.cycle, backend=backend,
                           state_root=self.state, **kwargs)

    def _enable_quote_gate(self, version=None):
        config = yaml.safe_load(self.config.read_text(encoding='utf-8'))
        config.setdefault('prompts', {})['version'] = version or harness.EVIDENCE_GATED_PROMPT_VERSION
        self.config.write_text(yaml.safe_dump(config), encoding='utf-8')
        self.bundle['sources'][0]['original_quote_blocks'] = [
            '第一段：作者\n区分写入和使用。', '第二段：作者记录时间。']
        self.bundle['sources'][1]['original_quote_blocks'] = ['独立原文讨论索引。']

    @staticmethod
    def _v5_generation():
        quote = lambda source, value: {'source_id': source, 'quote': value}
        current = quote('R1', '作者\n区分写入和使用。')
        history = quote('H1', '独立原文讨论索引。')
        return {'report': {'title': '未经引文审阅的标题', 'body': '未经引文审阅的报告正文',
            'claims': [
                {'section': '导读', 'title': '从“写入”到“使用”的机制问题',
                 'text': '作者区分“写入”和“使用”；另一份资料讨论索引。二者共同提出如何保存和定位信息的问题。',
                 'citations': [current, history]},
                {'section': '问题与背景', 'text': '来源区分记忆写入与使用这两个环节。',
                 'citations': [current]},
                {'section': '方法与机制', 'text': '一份原文区分写入和使用，另一份讨论索引。',
                 'citations': [current, history]},
                {'section': '结果与比较', 'text': '这些材料分别讨论了记忆使用与索引。',
                 'citations': [current, history]},
                {'section': '结果与比较', 'text': '独立审阅否决的结果不应出现。',
                 'citations': [current]},
                {'section': '适用边界', 'text': '这些原文只记录了机制，效果尚需进一步验证。',
                 'citations': [current]},
                {'section': '综合判断', 'text': '据此推测，记忆能否被利用与索引方式有关。',
                 'citations': [current, history]},
                {'section': '方法与机制', 'text': '伪造引文支撑的段落不应出现。',
                 'citations': [quote('R1', '根本不存在的原文')]},
                {'section': '方法与机制', 'text': '只获半数引文审阅的段落不应出现。',
                 'citations': [current, history]},
            ]},
            'insights': [{'title': '“写入”与“使用”应分别检验',
                          'body': '原文把写入与使用区分开来，因此可能存在不同的失败环节。\n\n'
                                  '这提示我们分别检查保存与索引过程；这一判断仍需统一任务验证。',
                          'citations': [current, history]}],
            'topics': [{'angle': '记忆怎样写下并找到？', 'citations': [current]}],
            'summary': '未经引文审阅的顶层摘要'}

    @staticmethod
    def _v5_review(quality='complete'):
        report_indices = [0, 1, 2, 3, 5, 6]
        checks = [{'location': 'report.claims[%s]' % index, 'citation_index': citation_index,
                   'evidence_status': 'supported'}
                  for index in report_indices
                  for citation_index in range(2 if index in (0, 2, 3, 6) else 1)]
        checks += [{'location': 'report.claims[4]', 'evidence_status': 'unsupported'},
                   {'location': 'report.claims[7]', 'citation_index': 0,
                    'evidence_status': 'supported'},
                   {'location': 'insights[0]', 'citation_index': 0,
                    'evidence_status': 'supported'},
                   {'location': 'insights[0]', 'citation_index': 1,
                    'evidence_status': 'supported'},
                   {'location': 'topics[0]', 'citation_index': 0,
                    'evidence_status': 'supported'}]
        return {'report_quality': quality,
                'quality_issues': [] if quality == 'complete' else ['缺少关键机制步骤。'],
                'checks': checks}

    def test_v5_renders_reviewed_chinese_article_with_evidence_at_end(self):
        self._enable_quote_gate(harness.NARRATIVE_GATED_PROMPT_VERSION)
        backend = RecordingBackend(scripts={
            'generation': self._v5_generation(), 'review': self._v5_review()})
        result = self.run_harness(backend)
        self.assertEqual(result['status'], 'complete')
        self.assertEqual(backend.calls, [('start', 'generation'), ('start', 'review')])
        self.assertEqual(result['evidence_gate'], harness.ORIGINAL_QUOTES_GATE)
        files = {Path(path).name: (self.root / path).read_text(encoding='utf-8')
                 for path in result['outputs']}
        report = files['report.md']
        prose, appendix = report.split('## 原文依据', 1)
        self.assertIn('# 从“写入”到“使用”的机制问题', prose)
        for heading in ('先看主要结论', '这些研究要解决什么问题', '方法怎样运作',
                        '结果说明了什么', '放在一起如何理解', '哪些边界不能忽略'):
            self.assertIn('## ' + heading, prose)
        self.assertLess(prose.index('## 方法怎样运作'), prose.index('## 结果说明了什么'))
        self.assertLess(prose.index('## 放在一起如何理解'), prose.index('## 哪些边界不能忽略'))
        self.assertIn('## 研究洞察：“写入”与“使用”应分别检验', prose)
        self.assertIn('不同的失败环节。\n\n这提示我们分别检查', prose)
        self.assertNotIn('[已采集原文]', prose)
        self.assertIn('<details>', appendix)
        self.assertIn('[已采集原文]', appendix)
        for removed in ('独立审阅否决的结果', '伪造引文支撑的段落',
                        '只获半数引文审阅的段落',
                        '根本不存在的原文', '未经引文审阅的标题',
                        '未经引文审阅的报告正文', '未经引文审阅的顶层摘要'):
            self.assertNotIn(removed, report)
        projected = yaml.safe_load(files['candidate.yaml'])
        self.assertEqual(projected['narrative_version'], 1)
        self.assertEqual(projected['report']['title'], '从“写入”到“使用”的机制问题')
        self.assertEqual(len(projected['report']['claims']), 8)
        self.assertEqual(len(projected['insights']), 1)

    def test_v5_incomplete_report_does_not_export(self):
        self._enable_quote_gate(harness.NARRATIVE_GATED_PROMPT_VERSION)
        backend = RecordingBackend(scripts={
            'generation': self._v5_generation(),
            'review': self._v5_review('incomplete'),
            'revision': self._v5_generation(),
            'review_revision': self._v5_review('incomplete')})
        result = self.run_harness(backend)
        self.assertEqual(result['status'], 'failed')
        self.assertEqual(result['reason'], 'report_quality_incomplete')
        self.assertEqual(backend.calls, [('start', 'generation'), ('start', 'review'),
                                         ('continue_turn', 'revision'), ('start', 'review_revision')])
        self.assertEqual(self.run_harness(backend)['status'], 'failed')
        self.assertEqual(len(backend.calls), 4)
        self.assertFalse((self.root / 'insights/test/agent_memory' / self.cycle / 'report.md').exists())

    def test_v5_revision_repairs_incomplete_report_and_resume_binds_final_proof(self):
        self._enable_quote_gate(harness.NARRATIVE_GATED_PROMPT_VERSION)
        revision = self._v5_generation()
        revision['report']['claims'][0]['text'] = '修订导读：原文讨论记忆的写入、使用与索引。'
        backend = RecordingBackend(scripts={
            'generation': self._v5_generation(),
            'review': self._v5_review('incomplete'),
            'revision': revision,
            'review_revision': self._v5_review()},
            observed={'generation': 'fixture-generator', 'review': 'fixture-reviewer',
                      'revision': 'fixture-generator', 'review_revision': 'fixture-reviewer'})
        self.assertEqual(self.run_harness(backend, fail_after='review')['status'], 'interrupted')
        self.assertEqual(backend.calls, [('start', 'generation'), ('start', 'review')])
        result = self.run_harness(backend)
        self.assertEqual(result['status'], 'complete')
        self.assertEqual(backend.calls, [('start', 'generation'), ('start', 'review'),
                                         ('continue_turn', 'revision'), ('start', 'review_revision')])
        files = {Path(path).name: self.root / path for path in result['outputs']}
        report = files['report.md'].read_text(encoding='utf-8')
        self.assertIn('修订导读', report)
        self.assertEqual(yaml.safe_load(files['candidate.yaml'].read_text())['report']['claims'][0]['text'],
                         '修订导读：原文讨论记忆的写入、使用与索引。')
        candidate_proof = yaml.safe_load(files['candidate.yaml'].read_text())
        review_proof = yaml.safe_load(files['review.yaml'].read_text())
        self.assertEqual(review_proof['candidate_sha256'], harness._sha(candidate_proof))
        self.assertEqual(review_proof['review']['report_quality'], 'complete')
        self.assertEqual(review_proof['observed_model'], 'fixture-reviewer')
        self.assertEqual(review_proof['requested_model'], result['models']['review']['requested_model'])
        self.assertEqual(result['models']['generation']['observed_model'], 'fixture-generator')
        checkpoint = harness._checkpoint(next(self.state.rglob('state.json')))
        final_response = checkpoint['tasks']['review_revision']['result']['final_response']
        self.assertEqual(review_proof['response_sha256'], harness._sha(final_response.encode()))
        self.assertEqual(self.run_harness(backend)['status'], 'complete')
        self.assertEqual(len(backend.calls), 4)

    def test_v5_structural_loss_triggers_revision_even_when_verdict_complete(self):
        self._enable_quote_gate(harness.NARRATIVE_GATED_PROMPT_VERSION)
        first_review = self._v5_review()
        first_review['checks'] = [check for check in first_review['checks']
                                  if check['location'] != 'report.claims[0]']
        backend = RecordingBackend(scripts={
            'generation': self._v5_generation(), 'review': first_review,
            'revision': self._v5_generation(), 'review_revision': self._v5_review()})
        self.assertEqual(self.run_harness(backend)['status'], 'complete')
        self.assertEqual(len(backend.calls), 4)
        revision_task = next(task for task in backend.tasks.values() if task.phase == 'revision')
        self.assertIn('缺少可核验的导读', revision_task.instructions)

    def test_v5_only_lead_survives_triggers_revision(self):
        self._enable_quote_gate(harness.NARRATIVE_GATED_PROMPT_VERSION)
        first_review = self._v5_review()
        first_review['checks'] = [check for check in first_review['checks']
                                  if check['location'] == 'report.claims[0]']
        backend = RecordingBackend(scripts={
            'generation': self._v5_generation(), 'review': first_review,
            'revision': self._v5_generation(), 'review_revision': self._v5_review()})
        self.assertEqual(self.run_harness(backend)['status'], 'complete')
        self.assertEqual(len(backend.calls), 4)
        revision_task = next(task for task in backend.tasks.values() if task.phase == 'revision')
        self.assertIn('缺少导读以外的必要解释层次', revision_task.instructions)

    def test_v5_unknown_revision_resumes_without_duplicate_generation(self):
        self._enable_quote_gate(harness.NARRATIVE_GATED_PROMPT_VERSION)
        backend = RecordingBackend(scripts={
            'generation': self._v5_generation(), 'review': self._v5_review('incomplete'),
            'revision': {'_status': 'blocked_unknown', 'response': None},
            'review_revision': self._v5_review()},
            inspected={'revision': self._v5_generation()})
        self.assertEqual(self.run_harness(backend)['status'], 'blocked_unknown')
        self.assertEqual(self.run_harness(backend)['status'], 'complete')
        self.assertEqual(backend.calls, [('start', 'generation'), ('start', 'review'),
                                         ('continue_turn', 'revision'), ('inspect', 'revision'),
                                         ('start', 'review_revision')])

    def test_v5_complete_verdict_with_optional_quality_note_does_not_block(self):
        self._enable_quote_gate(harness.NARRATIVE_GATED_PROMPT_VERSION)
        review = self._v5_review()
        review['quality_issues'] = ['可以把标题写得更简洁。']
        backend = RecordingBackend(scripts={
            'generation': self._v5_generation(), 'review': review})
        self.assertEqual(self.run_harness(backend)['status'], 'complete')
        self.assertEqual(backend.calls, [('start', 'generation'), ('start', 'review')])

    def test_v5_respects_revision_limit(self):
        self._enable_quote_gate(harness.NARRATIVE_GATED_PROMPT_VERSION)
        config = yaml.safe_load(self.config.read_text(encoding='utf-8'))
        config['limits']['max_revisions'] = 0
        self.config.write_text(yaml.safe_dump(config), encoding='utf-8')
        backend = RecordingBackend(scripts={
            'generation': self._v5_generation(), 'review': self._v5_review('incomplete')})
        result = self.run_harness(backend)
        self.assertEqual((result['status'], result['reason']), ('failed', 'report_quality_incomplete'))
        self.assertEqual(len(backend.calls), 2)

    def test_v5_reserves_budget_for_independent_rereview(self):
        self._enable_quote_gate(harness.NARRATIVE_GATED_PROMPT_VERSION)
        config = yaml.safe_load(self.config.read_text(encoding='utf-8'))
        config['limits']['max_agent_turns'] = 3
        self.config.write_text(yaml.safe_dump(config), encoding='utf-8')
        backend = RecordingBackend(scripts={
            'generation': self._v5_generation(), 'review': self._v5_review('incomplete')})
        result = self.run_harness(backend)
        self.assertEqual((result['status'], result['reason']), ('failed', 'agent_turn_limit'))
        self.assertEqual(backend.calls, [('start', 'generation'), ('start', 'review')])

    def test_v6_keeps_unverified_report_insight_and_topic_prose_with_visible_warnings(self):
        self._enable_quote_gate(harness.NARRATIVE_WARN_PROMPT_VERSION)
        generation = self._v5_generation()
        generation['report']['claims'][7]['citations'].append(
            {'source_id': 'R99', 'quote': '不存在的来源引用'})
        generation['report']['claims'].append({
            'section': '适用边界', 'text': '这段没有引文，仍应让读者看到并提示核实。',
            'citations': []})
        generation['insights'].append({
            'title': '尚待检验的判断', 'body': '这条洞察仍需要原文证据。', 'citations': []})
        generation['topics'].append({'angle': '缺少原文引文的选题', 'citations': []})
        review = self._v5_review()
        review['checks'].append({'location': 'report.claims[4]', 'citation_index': 0,
                                 'evidence_status': 'unsupported'})
        backend = RecordingBackend(scripts={
            'generation': generation, 'review': review})
        result = self.run_harness(backend)
        self.assertEqual(result['status'], 'complete')
        self.assertEqual(result['evidence_gate'], harness.ORIGINAL_QUOTES_WARN_GATE)
        self.assertEqual(backend.calls, [('start', 'generation'), ('start', 'review')])
        files = {Path(path).name: self.root / path for path in result['outputs']}
        report = files['report.md'].read_text(encoding='utf-8')
        for retained in ('独立审阅否决的结果不应出现', '伪造引文支撑的段落不应出现',
                         '只获半数引文审阅的段落不应出现',
                         '这段没有引文，仍应让读者看到并提示核实',
                         '这条洞察仍需要原文证据'):
            self.assertIn(retained, report)
        self.assertIn('> 证据提示：', report)
        self.assertIn('未在本批已采集原文中逐字找到', report)
        self.assertIn('未提供原文引文', report)
        self.assertIn('未获独立审阅确认', report)
        self.assertIn('被独立审阅判为未支持本段', report)
        self.assertIn('来源编号未在本批资料中', report)
        topic = files['topic-2.md'].read_text(encoding='utf-8')
        self.assertIn('缺少原文引文的选题', topic)
        self.assertIn('> 证据提示：未提供原文引文', topic)
        candidate = yaml.safe_load(files['candidate.yaml'].read_text(encoding='utf-8'))
        self.assertEqual(candidate['narrative_version'], 2)
        self.assertEqual(len(candidate['report']['claims']), 10)
        self.assertEqual(len(candidate['insights']), 2)
        self.assertEqual(len(candidate['topics']), 2)
        self.assertEqual(harness._candidate(json.dumps(candidate, ensure_ascii=False), self.bundle,
            advisory=True, evidence_gated=True, narrative_gated=True, evidence_warning=True), candidate)

    def test_v6_substantive_coverage_failure_still_blocks_when_revision_disabled(self):
        self._enable_quote_gate(harness.NARRATIVE_WARN_PROMPT_VERSION)
        config = yaml.safe_load(self.config.read_text(encoding='utf-8'))
        config['limits']['max_revisions'] = 0
        self.config.write_text(yaml.safe_dump(config), encoding='utf-8')
        generation = self._v5_generation()
        for claim in generation['report']['claims']:
            claim['citations'] = []
        review = self._v5_review('incomplete')
        review['quality_issues'] = ['遗漏了方法的关键步骤，读者无法理解机制。']
        result = self.run_harness(RecordingBackend(scripts={
            'generation': generation, 'review': review}))
        self.assertEqual((result['status'], result['reason']), ('failed', 'report_quality_incomplete'))
        self.assertIn('遗漏了方法的关键步骤', result['quality_issues'][0])

    def test_v6_unverified_lead_remains_in_report(self):
        self._enable_quote_gate(harness.NARRATIVE_WARN_PROMPT_VERSION)
        generation = self._v5_generation()
        generation['report']['claims'][0]['citations'] = []
        review = self._v5_review()
        review['checks'] = [check for check in review['checks']
                            if check['location'] != 'report.claims[0]']
        backend = RecordingBackend(scripts={'generation': generation, 'review': review})
        result = self.run_harness(backend)
        self.assertEqual(result['status'], 'complete')
        self.assertEqual(backend.calls, [('start', 'generation'), ('start', 'review')])
        report_path = next(path for path in result['outputs'] if path.endswith('/report.md'))
        report = (self.root / report_path).read_text(encoding='utf-8')
        self.assertIn('作者区分“写入”和“使用”', report)
        self.assertIn('> 证据提示：未提供原文引文', report)

    def test_v6_missing_review_checks_warns_without_blocking(self):
        self._enable_quote_gate(harness.NARRATIVE_WARN_PROMPT_VERSION)
        backend = RecordingBackend(scripts={
            'generation': self._v5_generation(),
            'review': {'report_quality': 'complete', 'quality_issues': []}})
        result = self.run_harness(backend)
        self.assertEqual(result['status'], 'complete')
        report_path = next(path for path in result['outputs'] if path.endswith('/report.md'))
        report = (self.root / report_path).read_text(encoding='utf-8')
        self.assertIn('作者区分“写入”和“使用”', report)
        self.assertIn('未获独立审阅确认', report)

    def test_v4_emits_only_claims_with_surviving_original_quote_and_drops_loose_prose(self):
        self._enable_quote_gate()
        citation = lambda identifier, quote: {'source_id': identifier, 'quote': quote}
        valid = citation('R1', '作者\t区分写入和使用。')
        historic = citation('H1', '独立原文讨论索引。')
        generation = {'report': {'title': '不应保留标题', 'body': '绕过证据的报告',
            'claims': [
                {'text': '保留的观点', 'citations': [valid, valid, historic,
                    citation('R1', '已审阅总结'), citation('H1', '作者记录时间。')]},
                {'text': '跨原文块不能成立', 'citations': [citation('R1', '使用。 第二段')]},
                {'text': '所有引用错误', 'citations': [citation('R1', '根本不存在')]},
                {'text': '[借用链接](https://example.test)', 'citations': [valid]},
                {'text': '审阅否决整条', 'citations': [historic]},
                {'text': '第二条幸存', 'citations': [valid]},
                {'text': '漏评所以删除', 'citations': [historic]},
            ]},
            'insights': [{'body': '有证据的洞察', 'citations': [valid]},
                         {'body': '没有证据的洞察', 'source_ids': ['R1']}],
            'topics': [{'angle': '原文支撑选题', 'citations': [historic],
                        'title': '不应保留选题标题', 'audience': '不应保留受众'},
                       {'angle': '删除无证据选题', 'citations': [citation('X', '作者记录时间。')]}],
            'summary': '不应保留额外摘要'}
        review = {'notes': '不应保留审阅自由文本', 'checks': [
            {'location': 'report.claims[0]', 'citation_index': 0, 'evidence_status': 'supported'},
            {'location': 'report.claims[0]', 'citation_index': 1, 'evidence_status': 'supported'},
            {'location': 'report.claims[0]', 'citation_index': 1, 'evidence_status': 'unsupported',
             'reason': '不应保留审阅理由'},
            {'location': 'report.claims[1]', 'citation_index': 0, 'evidence_status': 'supported'},
            {'location': 'report.claims[1]', 'evidence_status': 'unsupported'},
            {'location': 'report.claims[2]', 'citation_index': 0, 'evidence_status': 'supported'},
            {'location': 'insights[0]', 'citation_index': 0, 'evidence_status': 'supported'},
            {'location': 'insights[0]', 'citation_index': True, 'evidence_status': 'unsupported'},
            {'location': 'topics[0]', 'citation_index': 0, 'evidence_status': 'supported'},
            {'location': 'topics[0]', 'citation_index': 99, 'evidence_status': 'unsupported'}]}
        backend = RecordingBackend(scripts={'generation': generation, 'review': review})
        interrupted = self.run_harness(backend, fail_after='generation')
        self.assertEqual(interrupted['status'], 'interrupted')
        completed = self.run_harness(backend)
        self.assertEqual(backend.calls, [('start', 'generation'), ('start', 'review')])
        self.assertEqual(completed['evidence_gate'], harness.ORIGINAL_QUOTES_GATE)
        self.assertEqual(completed['status'], 'complete')
        files = {Path(p).name: (self.root / p).read_text(encoding='utf-8') for p in completed['outputs']}
        report = files['report.md']
        for expected in ['保留的观点', '作者 区分写入和使用。', '第二条幸存', '有证据的洞察']:
            self.assertIn(expected, report)
        for rejected in ['独立原文讨论索引。', '审阅否决整条', '已审阅总结', '根本不存在',
                         '跨原文块不能成立', '借用链接', '绕过证据的报告', '没有证据的洞察', '漏评所以删除']:
            self.assertNotIn(rejected, report)
        self.assertIn('原文支撑选题', files['topic-1.md'])
        self.assertNotIn('不应保留', ''.join(files.values()))
        original_candidate = yaml.safe_load(files['candidate.yaml'])
        proof = yaml.safe_load(files['review.yaml'])
        self.assertEqual(proof['candidate_sha256'], harness._sha(original_candidate))
        self.assertEqual(len(original_candidate['report']['claims'][0]['citations']), 2)
        self.assertEqual(harness._candidate(original_candidate, self.bundle, evidence_gated=True),
                         original_candidate)

    def test_v4_all_unsupported_yields_no_insight_and_no_topic(self):
        self._enable_quote_gate()
        quote = {'source_id': 'R1', 'quote': '作者记录时间。'}
        generation = {'report': {'body': '不能从报告正文绕过'},
                      'insights': [{'body': '潜在洞察', 'citations': [quote]}],
                      'topics': [{'angle': '潜在选题', 'citations': [quote]}]}
        review = {'checks': []}  # No positive semantic verification is not approval.
        result = self.run_harness(RecordingBackend(scripts={'generation': generation, 'review': review}))
        self.assertEqual(result['status'], 'no_insight')
        self.assertFalse(any('topic-' in name for name in result['outputs']))
        report = next(name for name in result['outputs'] if name.endswith('/report.md'))
        self.assertNotIn('潜在洞察', (self.root / report).read_text(encoding='utf-8'))

    def test_accuracy_review_preserves_all_insights_and_only_writes_test(self):
        backend = RecordingBackend()
        result = self.run_harness(backend)
        self.assertEqual(result['status'], 'complete')
        self.assertEqual(backend.calls, [('start', 'generation'), ('start', 'review')])
        self.assertEqual(result['task_count'], 2)
        self.assertEqual(result['turn_count'], 2)
        self.assertIsNone(result['model_request_count'])
        receipt = yaml.safe_load((self.root / result['receipt_path']).read_text(encoding='utf-8'))
        self.assertIsNone(receipt['model_request_count'])
        tasks = {task.phase: task for task in backend.tasks.values()}
        self.assertNotEqual(tasks['generation'].model, tasks['review'].model)
        outputs = list((self.root / 'insights').rglob('*.md'))
        self.assertTrue(outputs)
        text = '\n'.join(path.read_text(encoding='utf-8') for path in outputs)
        for number in range(3):
            self.assertIn('观察%s' % number, text)
        for parent in ['insights', 'articles']:
            for path in (self.root / parent).rglob('*.md'):
                self.assertIn('test', path.relative_to(self.root).parts)

    def test_weekly_ceiling_blocks_fresh_tasks_but_keeps_completed_output(self):
        backend = RecordingBackend()
        full = {'slot': 'fixture', 'reserved_calls': 100, 'limit': 100}
        with patch('weekly_budget.snapshot', return_value=full):
            stopped = self.run_harness(backend)
        self.assertEqual((stopped['status'], stopped['reason'], stopped['failure_phase']),
                         ('truncated', 'weekly_request_limit', 'generation'))
        self.assertEqual(stopped['task_count'], 0)
        self.assertEqual(backend.calls, [])
        self.assertNotIn('receipt_path', stopped)

        with patch('weekly_budget.snapshot', side_effect=[None, full]):
            stopped = self.run_harness(backend)
        self.assertEqual((stopped['status'], stopped['failure_phase']), ('truncated', 'review'))
        self.assertEqual(backend.calls, [('start', 'generation')])

        with patch('weekly_budget.snapshot', return_value=None):
            complete = self.run_harness(backend)
        with patch('weekly_budget.snapshot', side_effect=AssertionError('cached run reads cap')):
            cached = self.run_harness(backend)
        self.assertEqual(complete['status'], 'complete')
        self.assertEqual(cached['output_hashes'], complete['output_hashes'])
        self.assertEqual(backend.calls, [('start', 'generation'), ('start', 'review')])

    def test_weekly_ceiling_preserves_unknown_inspection(self):
        backend = RecordingBackend(
            scripts={'generation': {'_status': 'blocked_unknown'}, 'review': {'decision': 'pass'}},
            inspected={'generation': candidate()})
        self.assertEqual(self.run_harness(backend)['status'], 'blocked_unknown')
        full = {'slot': 'fixture', 'reserved_calls': 100, 'limit': 100}
        with patch('weekly_budget.snapshot', return_value=full):
            stopped = self.run_harness(backend)
        self.assertEqual((stopped['status'], stopped['failure_phase']), ('truncated', 'review'))
        self.assertEqual(backend.calls, [('start', 'generation'), ('inspect', 'generation')])

    def test_weekly_gateway_denial_does_not_retry_and_is_not_an_admission(self):
        backend = RecordingBackend(scripts={'generation': candidate(), 'review': {
            '_status': 'failed', 'failure_code': 'rate_limit_exceeded',
            'gateway_observation': {'phase': 'reservation', 'code': 'weekly_request_limit',
                                    'http_status': 429, 'private_detail': 'MUST_NOT_LEAK'},
        }})
        result = self.run_harness(backend)
        self.assertEqual((result['status'], result['reason'], result['failure_phase']),
                         ('truncated', 'weekly_request_limit', 'review'))
        self.assertEqual(result['failure_code'], 'weekly_request_limit')
        self.assertNotIn('receipt_path', result)
        self.assertFalse(result['production_accepted'])
        self.assertNotIn('MUST_NOT_LEAK', repr(result))
        self.assertEqual(self.run_harness(backend, retry_failed=True)['status'], 'truncated')
        self.assertEqual(backend.calls, [('start', 'generation'), ('start', 'review')])

    def test_bad_budget_state_is_not_reported_as_exhausted(self):
        backend = RecordingBackend()
        with patch('weekly_budget.snapshot', side_effect=harness.store.OfflineError('bad ledger')):
            stopped = self.run_harness(backend)
        self.assertEqual((stopped['status'], stopped['reason']), ('failed', 'weekly_budget_unavailable'))
        self.assertEqual(backend.calls, [])

    def test_unknown_generation_is_inspected_without_resending(self):
        backend = RecordingBackend(
            scripts={'generation': {'_status': 'blocked_unknown'},
                     'review': {'decision': 'pass'}},
        )
        self.assertEqual(self.run_harness(backend, retry_failed=True)['status'], 'blocked_unknown')
        self.assertEqual(self.run_harness(backend)['status'], 'blocked_unknown')
        self.assertEqual(backend.calls.count(('start', 'generation')), 1)
        backend.inspected['generation'] = candidate()
        self.assertEqual(self.run_harness(backend)['status'], 'complete')
        self.assertEqual(backend.calls.count(('start', 'generation')), 1)
        self.assertIn(('inspect', 'generation'), backend.calls)

    @staticmethod
    def _confirmed_stream_interruption():
        return {'_status': 'interrupted', 'failure_class': 'codex_turn_interrupted',
                'failure_code': 'interrupted', 'gateway_observation': {
                    'phase': 'stream', 'code': 'response_stream_interrupted'}}

    def test_automatic_stream_retry_does_not_spend_the_business_review_turn(self):
        config = yaml.safe_load(self.config.read_text(encoding='utf-8'))
        config['limits']['max_agent_turns'] = 2
        self.config.write_text(yaml.safe_dump(config), encoding='utf-8')
        backend = RecordingBackend(scripts={'generation': self._confirmed_stream_interruption(),
                                            'review': {'decision': 'pass'}})
        def recover(_seconds):
            backend.scripts['generation'] = candidate()
        with patch.object(harness, 'sleep', side_effect=recover) as wait:
            result = self.run_harness(backend)
        self.assertEqual(result['status'], 'complete')
        self.assertEqual(result['failed_retry_count'], 1)
        self.assertEqual(result['stream_retry_count'], 1)
        self.assertEqual(backend.calls, [('start', 'generation'), ('start', 'generation'),
                                         ('start', 'review')])
        self.assertTrue(any(key.endswith('/generation-attempt-2') for key in backend.handles))
        wait.assert_called_once_with(1)

    def test_stream_retries_stop_after_five_and_do_not_reset_on_resume(self):
        backend = RecordingBackend(scripts={'generation': self._confirmed_stream_interruption()})
        with patch.object(harness, 'sleep') as wait:
            first = self.run_harness(backend)
            second = self.run_harness(backend, retry_failed=True)
        self.assertEqual((first['status'], first['reason']), ('failed', 'stream_retry_limit_reached'))
        self.assertEqual(second['reason'], first['reason'])
        self.assertEqual(first['stream_retry_count'], 5)
        self.assertEqual(backend.calls, [('start', 'generation')] * 6)
        self.assertEqual([c.args[0] for c in wait.call_args_list], [1, 2, 4, 8, 16])

    def test_stream_observation_does_not_resend_an_unknown_turn(self):
        unknown = {**self._confirmed_stream_interruption(), '_status': 'blocked_unknown'}
        backend = RecordingBackend(scripts={'generation': unknown})
        with patch.object(harness, 'sleep') as wait:
            self.assertEqual(self.run_harness(backend)['status'], 'blocked_unknown')
            self.assertEqual(self.run_harness(backend, retry_failed=True)['status'], 'blocked_unknown')
        self.assertEqual(backend.calls, [('start', 'generation'), ('inspect', 'generation')])
        wait.assert_not_called()

    def test_stream_retry_respects_weekly_cutoff_before_second_dispatch(self):
        backend = RecordingBackend(scripts={'generation': self._confirmed_stream_interruption()})
        with patch.object(harness, 'sleep') as wait, patch.object(
                codex, 'weekly_budget_cutoff', side_effect=[False, True]):
            result = self.run_harness(backend)
        self.assertEqual((result['status'], result['reason']), ('truncated', 'weekly_request_limit'))
        self.assertEqual(backend.calls, [('start', 'generation')])
        wait.assert_not_called()

    def test_legacy_stream_retry_preserves_the_required_fourth_business_turn(self):
        self._enable_quote_gate(harness.NARRATIVE_WARN_PROMPT_VERSION)
        backend = RecordingBackend(scripts={
            'generation': self._v5_generation(), 'review': self._v5_review('incomplete'),
            'revision': self._confirmed_stream_interruption(),
            'review_revision': self._v5_review()})
        def recover(_seconds):
            backend.scripts['revision'] = self._v5_generation()
        with patch.object(harness, 'sleep', side_effect=recover):
            result = self.run_harness(backend)
        self.assertEqual(result['status'], 'complete')
        self.assertEqual(result['stream_retry_count'], 1)
        self.assertEqual(backend.calls, [('start', 'generation'), ('start', 'review'),
            ('continue_turn', 'revision'), ('continue_turn', 'revision'),
            ('start', 'review_revision')])

    def test_terminal_502_revision_retry_cannot_strand_required_rereview(self):
        self._enable_quote_gate(harness.NARRATIVE_WARN_PROMPT_VERSION)
        backend = RecordingBackend(scripts={
            'generation': self._v5_generation(), 'review': self._v5_review('incomplete'),
            'revision': {'_status': 'failed', 'failure_class': 'codex_turn_failed',
                         'failure_code': 'http_connection_failed', 'gateway_observation': {
                             'phase': 'upstream', 'code': 'upstream_unavailable', 'http_status': 502}}})
        self.assertEqual(self.run_harness(backend)['failure_phase'], 'revision')
        final = self.run_harness(backend, retry_failed=True)
        self.assertEqual(final['reason'], 'agent_turn_limit')
        self.assertEqual(backend.calls, [('start', 'generation'), ('start', 'review'),
                                         ('continue_turn', 'revision')])

    def test_explicit_failed_review_retry_keeps_the_generation_and_original_attempt(self):
        backend = RecordingBackend(scripts={
            'generation': candidate(), 'review': {'_status': 'failed'},
        })
        self.assertEqual(self.run_harness(backend)['status'], 'failed')
        self.assertEqual(self.run_harness(backend)['status'], 'failed')
        self.assertEqual(backend.calls, [('start', 'generation'), ('start', 'review')])
        backend.scripts['review'] = {'decision': 'pass'}
        result = self.run_harness(backend, retry_failed=True)
        self.assertEqual(result['status'], 'complete')
        self.assertEqual(result['failed_retry_count'], 1)
        self.assertEqual(result['task_count'], 3)
        self.assertEqual(backend.calls.count(('start', 'generation')), 1)
        self.assertEqual(backend.calls.count(('start', 'review')), 2)
        self.assertTrue(any(key.endswith('/review-attempt-2') for key in backend.handles))
        state = harness._checkpoint(next(self.state.rglob('state.json')))
        archived = state['failed_attempts'][0]
        self.assertEqual(archived['phase'], 'review')
        self.assertEqual(archived['task']['status'], 'failed')
        self.assertEqual(state['tasks']['review']['attempt'], 2)

    def test_repeated_explicit_failure_is_bounded_and_does_not_spend_a_third_attempt(self):
        backend = RecordingBackend(scripts={'generation': {'_status': 'failed'}})
        self.assertEqual(self.run_harness(backend)['status'], 'failed')
        self.assertEqual(self.run_harness(backend, retry_failed=True)['status'], 'failed')
        final = self.run_harness(backend, retry_failed=True)
        self.assertEqual(final['reason'], 'failed_retry_limit_reached')
        self.assertEqual(final['failed_retry_count'], 1)
        self.assertEqual(backend.calls, [('start', 'generation'), ('start', 'generation')])

    def test_completed_generation_is_reused_after_interruption(self):
        config = yaml.safe_load(self.config.read_text(encoding='utf-8'))
        config.pop('prompts', None)
        self.config.write_text(yaml.safe_dump(config), encoding='utf-8')
        backend = RecordingBackend()
        self.run_harness(backend, fail_after='generation')
        # The next day/new history must not change an already frozen task.
        with patch.object(harness, 'prepare_codex_bundle',
                          side_effect=AssertionError('Resume must use its frozen corpus')):
            self.assertEqual(self.run_harness(backend)['status'], 'complete')
        self.assertEqual(backend.calls.count(('start', 'generation')), 1)
        tasks = {task.phase: task for task in backend.tasks.values()}
        self.assertTrue(tasks['review'].instructions.startswith(harness.EVIDENCE_REVIEW + '\n候选：'))

    def test_export_retry_reuses_review(self):
        backend = RecordingBackend()
        self.run_harness(backend, fail_after='export')
        self.assertEqual(self.run_harness(backend)['status'], 'complete')
        self.assertEqual(backend.calls, [('start', 'generation'), ('start', 'review')])

    def test_export_retry_preserves_manual_edit(self):
        backend = RecordingBackend()
        self.run_harness(backend, fail_after='export')
        paths = [path for parent in ['insights', 'articles']
                 for path in (self.root / parent).rglob('*.md')
                 if self.cycle in path.parts]
        self.assertTrue(paths)
        selected = paths[0]
        selected.write_text('人工补充，必须保留。', encoding='utf-8')
        self.assertEqual(self.run_harness(backend)['status'], 'conflict')
        self.assertEqual(selected.read_text(encoding='utf-8'), '人工补充，必须保留。')
        self.assertEqual(backend.calls, [('start', 'generation'), ('start', 'review')])

    def test_revision_opinion_is_published_without_a_new_turn(self):
        config = yaml.safe_load(self.config.read_text(encoding='utf-8'))
        config['prompts'] = {'version': harness.CONCISE_PROMPT_VERSION}
        config['generation']['target_words'] = list(harness.CONCISE_TARGET_WORDS)
        self.config.write_text(yaml.safe_dump(config), encoding='utf-8')
        backend = RecordingBackend(scripts={
            'generation': candidate(1),
            'review': {'decision': 'revise', 'issues': [
                {'category': 'accuracy', 'location': 'report',
                 'reason': '应明确这是推测', 'suggestion': '限定结论范围'}]},
            'revision': candidate(1),
            'review_revision': {'decision': 'pass'},
        })
        result = self.run_harness(backend)
        self.assertEqual(result['status'], 'complete')
        self.assertEqual(result['review_decision'], 'revise')
        self.assertEqual(backend.calls, [('start', 'generation'), ('start', 'review')])
        tasks = {task.phase: task for task in backend.tasks.values()}
        self.assertIn('正文和洞察合计参考 700–1200 字', tasks['generation'].instructions)
        self.assertIn('只保留会改变判断或验证方法的细节', tasks['generation'].instructions)
        self.assertIn('自然、合乎语法的现代中文', tasks['generation'].instructions)
        report = (self.root / result['outputs'][0]).read_text()
        self.assertIn('应明确这是推测', report)
        self.assertEqual(self.run_harness(backend)['status'], 'complete')
        self.assertEqual(len(backend.calls), 2)

    def test_partial_structure_and_individual_evidence_gaps_preserve_other_insights(self):
        backend = RecordingBackend(scripts={
            'generation': {'outcome': 9, 'report': {'body': '报告正文'}, 'topics': 1,
                'insights': [{'title': '可用的观点', 'body': '仍然保留', 'source_ids': ['R1']},
                             {'title': '待核验的观点', 'body': '已有提及', 'source_ids': ['R9']}]},
            'review': {'decision': ['无效的判断格式'], 'issues': [
                {'location': 'insights[1]', 'evidence_status': 'unsupported', 'reason': '样本不适用'}]},
        })
        result = self.run_harness(backend)
        self.assertEqual(result['status'], 'complete')
        self.assertIsNone(result['review_decision'])
        report = (self.root / result['outputs'][0]).read_text()
        for phrase in ('报告正文', '仍然保留', '已有提及', '未提供可核验的证据', '所引证据未支持该结论', '样本不适用'):
            self.assertIn(phrase, report)

    def test_style_only_feedback_does_not_reject_or_rewrite(self):
        backend = RecordingBackend(scripts={
            'generation': candidate(1),
            'review': {'decision': 'revise', 'issues': [
                {'category': 'style', 'location': 'report',
                 'reason': '章节太少且没有反例小节', 'suggestion': '增加固定小节'}]},
        })
        self.assertEqual(self.run_harness(backend)['status'], 'complete')
        self.assertEqual(backend.calls, [('start', 'generation'), ('start', 'review')])

    def test_observed_same_model_cannot_claim_independent_model_review(self):
        backend = RecordingBackend(observed={'generation': 'same-runtime-model',
                                             'review': 'same-runtime-model'})
        self.assertNotIn(self.run_harness(backend)['status'], {'complete', 'no_insight'})
        self.assertFalse(list((self.root / 'insights').rglob('*.md')))

    def test_no_supported_insight_is_a_normal_outcome(self):
        backend = RecordingBackend(scripts={
            'generation': {'outcome': 'no_insight', 'insights': [], 'topics': [],
                           'report': {'title': '暂无线索', 'body': '本批不足以形成新的洞察。'}},
            'review': {'decision': 'pass'},
        })
        self.assertEqual(self.run_harness(backend)['status'], 'no_insight')
        self.assertFalse(list((self.root / 'articles').rglob('*.md')))


if __name__ == '__main__':
    unittest.main()
