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
            failure_class='connection_lost' if status == 'blocked_unknown' else None,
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

    def _enable_quote_gate(self):
        config = yaml.safe_load(self.config.read_text(encoding='utf-8'))
        config.setdefault('prompts', {})['version'] = harness.EVIDENCE_GATED_PROMPT_VERSION
        self.config.write_text(yaml.safe_dump(config), encoding='utf-8')
        self.bundle['sources'][0]['original_quote_blocks'] = [
            '第一段：作者\n区分写入和使用。', '第二段：作者记录时间。']
        self.bundle['sources'][1]['original_quote_blocks'] = ['独立原文讨论索引。']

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
