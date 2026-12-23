"""Collection -> detailed per-source summary; all sources/models are fictional."""

import json
from pathlib import Path
import sys
import unittest
from unittest import mock

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import batch
import cycle
import membership
import note_paths as notes
import offline as store
import research
import writing
import test_research_batch as fixtures
from test_collection_only import CollectionFetcher, FixedClock
from test_research_depth import detailed_response


class ResearchEntry(unittest.TestCase):
    def setUp(self):
        fixtures.ConfigDrivenResearchBatch.setUp(self)
        self.config = yaml.safe_load((fixtures.REPOSITORY / 'config/cycles/default.yaml').read_text())
        self.config['topic'] = 'agent_memory'
        self.config['models'] = {
            'research': 'fixture-research', 'insight': 'fixture-research', 'review': 'fixture-review'}
        self.config['discovery'].update(max_documents=2, max_per_source=1, max_candidates=20)
        self.config['discovery']['sources'] = [
            {'id': 'arxiv', 'adapter': 'arxiv', 'entry_url': 'https://export.arxiv.org/api/query'},
            {'id': 'letta', 'adapter': 'letta', 'entry_url': 'https://www.letta.com/blog/'}]
        self.config.pop('selection', None)
        (self.root / 'config/research_topics.yaml').write_text(yaml.safe_dump({
            'schema_version': 1, 'topics': {'agent_memory': {
                'name': 'Agent Memory', 'enabled': True, 'description': '虚构离线研究方向。',
                'scope': ['记忆与证据边界'], 'keywords': ['memory']}}}, allow_unicode=True))
        (self.root / 'config/membership_budget.yaml').write_text(yaml.safe_dump({
            'schema_version': 1, 'backend': 'chatgpt_plan', 'month_max_calls': 100}))
        (self.root / 'config/cycles').mkdir(exist_ok=True)
        self.config_path = self.root / 'config/cycles/default.yaml'
        self.config_path.write_text(yaml.safe_dump(self.config, allow_unicode=True, sort_keys=False))
        self.fetcher = CollectionFetcher()
        self.client.research_mutator = lambda result: (result.clear(), result.update(detailed_response()))
        mock.patch.object(cycle, 'datetime', FixedClock).start()
        self.member = mock.patch.object(membership, 'MembershipClient',
            side_effect=AssertionError('No implicit credential access')).start()
        self.insight = mock.patch.object(cycle.insight, 'run',
            side_effect=AssertionError('Research must not start Insight')).start()
        self.writer = mock.patch.object(writing, 'run',
            side_effect=AssertionError('Research must not start Writing')).start()
        # These checks exercise the frozen v8 evidence gate. New batches use
        # v9 and have their own article presentation check below.
        version = mock.patch.object(research, 'SUMMARY_PROMPT_VERSION', batch.EVIDENCE_PROMPT)
        version.start()
        self.addCleanup(version.stop)

    def collect(self):
        receipt = cycle.collect_originals(self.root, self.config_path, 'first', fetcher=self.fetcher)
        self.assertEqual(len(receipt['records']), 2)
        self.fetcher.calls.clear()
        return receipt

    def run_research(self, **kwargs):
        return research.run(self.root, self.config_path, 'first', client=self.client, **kwargs)

    def assert_research_only(self):
        self.assertEqual(self.fetcher.calls, [])
        self.member.assert_not_called()
        self.insight.assert_not_called()
        self.writer.assert_not_called()

    @mock.patch.object(research, 'SUMMARY_PROMPT_VERSION', batch.ADVISORY_PROMPT)
    def test_collection_to_detailed_reviewed_summaries_and_idempotent_resume(self):
        collection = self.collect()
        self.client.review_decisions = ['revise', 'pass', 'pass']
        result = self.run_research()
        self.assertEqual(result['status'], 'complete')
        self.assertEqual(result['completed_calls'], 4)
        self.assertEqual(len(result['summary_paths']), 2)
        self.assertFalse(result['insight_started'])
        self.assertFalse(result['writing_started'])
        self.assert_research_only()
        first_generation, first_review = (entry['payload'] for entry in self.client.calls[:2])
        self.assertEqual(first_generation, {key: value for key, value in first_review.items() if key != 'candidate'})
        self.assertEqual(first_generation['coverage'], 'full_text')
        self.assertTrue(any(self.fetcher.blog_tail in entry['payload']['original_material']
                            for entry in self.client.calls))
        originals = {record['key']: record['original_markdown_path'] for record in collection['records']}
        for item in result['items']:
            path = self.root / item['summary_path']
            self.assertEqual(notes.summary_ids(item['summary_path']), ('agent_memory', 'first', item['key']))
            self.assertEqual(path.parent.name, notes.save_date() + '_保存引用为何有助于核对~first')
            self.assertEqual(path.stem, '保存引用为何有助于核对~' + item['key'])
            text = path.read_text()
            metadata = yaml.safe_load(text.split('---', 2)[1])
            self.assertEqual(metadata['topic'], 'agent_memory')
            self.assertEqual(metadata['cycle_id'], 'first')
            self.assertEqual(metadata['coverage'], 'full_text')
            self.assertEqual(metadata['review_status'], 'advisory')
            self.assertEqual(metadata['collection_original'], originals[item['key']])
            self.assertNotIn('TEST', text)
            self.assertIn('## 保存引用为何有助于核对', text)
            self.assertIn('## 证据边界如何贯穿处理流程', text)
            article = text.split('## 资料来源与阅读范围')[0]
            self.assertNotIn('A1', article)
            self.assertIn('[阅读已采集的完整原文](../../../collection/agent_memory/', text)
        before = {path.relative_to(self.root): path.read_bytes()
                  for path in self.root.rglob('*') if path.is_file()}
        cached = self.run_research()
        self.assertTrue(cached['cached'])
        self.assertEqual(len(self.client.calls), 4)
        self.assertEqual(before, {path.relative_to(self.root): path.read_bytes()
                                  for path in self.root.rglob('*') if path.is_file()})

    def test_research_budget_can_allow_100_per_paper_and_batch(self):
        self.config['budget'].update(max_calls_per_cycle=100, research_max_calls=100,
                                     insight_max_calls=100, max_calls_per_item=100)
        self.config_path.write_text(yaml.safe_dump(self.config, allow_unicode=True, sort_keys=False))
        self.collect()
        result = self.run_research()
        self.assertEqual(result['status'], 'complete')
        batch_config = store.checked_yaml(
            self.root, 'reports/test/agent_memory/cycles/first/configs/research.yaml')
        self.assertEqual(batch_config['budget']['max_calls_per_item'], 100)
        self.assertEqual(batch_config['budget']['max_calls_per_batch'], 100)
        self.assertEqual(len(self.client.calls), 4)

    def test_new_batches_use_original_evidence_gate_prompts(self):
        self.collect()
        concise = detailed_response()
        concise['claims'] = concise['claims'][:3]
        self.client.research_mutator = lambda result: (result.clear(), result.update(concise))

        result = self.run_research()

        self.assertEqual(result['status'], 'complete')
        generation, review = batch.instructions_for(batch.EVIDENCE_PROMPT)
        self.assertEqual([call['instructions'] for call in self.client.calls], [generation, review] * 2)
        self.assertEqual(len(self.client.calls[1]['payload']['candidate']['claims']), 3)

    def test_v9_article_keeps_reviewed_structure_and_moves_quotes_after_prose(self):
        self.collect()
        with mock.patch.object(research, 'SUMMARY_PROMPT_VERSION', batch.EVIDENCE_ARTICLE_PROMPT):
            def candidate(value):
                import re
                raw = self.client.calls[-1]['payload']['original_material']
                quote = re.search(r'^A1: ([^\n]+)', raw, re.M).group(1)
                good = {'evidence_id': 'A1', 'quote': quote}
                value.clear()
                value.update(summary='未经证据门审阅的摘要', body='未经证据门审阅的正文',
                    limitations=['未经证据门审阅的限制'], claims=[
                        {'section': 'overview', 'kind': 'author_claim',
                         'text': '作者研究来源引用和证据边界，并提出保留来源引用的处理思路。',
                         'evidence': [good, {'evidence_id': 'A1', 'quote': '伪造的原文句子'}]},
                        {'section': 'problem', 'kind': 'author_claim',
                         'text': '问题是怎样让后续判断仍能追溯到原始材料。', 'evidence': [good]},
                        {'section': 'method', 'kind': 'author_claim',
                         'text': '处理方法先保存来源引用，再检查可支持的证据范围。', 'evidence': [good]},
                        {'section': 'results', 'kind': 'fact',
                         'text': '这项不受支持的性能结果必须删除。', 'evidence': [good]},
                        {'section': 'results', 'kind': 'author_claim',
                         'text': '作者说明来源引用可以帮助后续核对。', 'evidence': [good]},
                        {'section': 'limits', 'kind': 'inference',
                         'text': '这份材料不足以证明方法的量化性能优势。', 'evidence': [good]},
                    ])

            def review(value):
                candidate = self.client.calls[-1]['payload']['candidate']
                value['article_quality'] = 'pass'
                value['checks'] = [
                    {'claim_index': index,
                     'verdict': 'unsupported' if index == 3 else 'supported',
                     'evidence': [{**entry, 'verdict': 'supported'}
                                  for entry in claim['evidence']]}
                    for index, claim in enumerate(candidate['claims'])]

            self.client.research_mutator = candidate
            self.client.review_mutator = review
            result = self.run_research()

        self.assertEqual(result['status'], 'complete')
        self.assertEqual(len(result['summary_paths']), 2)
        generation, independent_review = batch.instructions_for(batch.EVIDENCE_ARTICLE_PROMPT)
        self.assertEqual([call['instructions'] for call in self.client.calls],
                         [generation, independent_review] * 2)
        for relative in result['summary_paths']:
            rendered = (self.root / relative).read_text()
            prose, appendix = rendered.split('## 逐段原文依据', 1)
            problem = ('## 论文要解决什么问题' if 'arxiv-' in relative
                       else '## 文章要解决什么问题')
            self.assertLess(prose.index('作者研究来源引用'), prose.index(problem))
            self.assertLess(prose.index(problem), prose.index('## 方法如何运作'))
            self.assertIn('## 结果与证据', prose)
            self.assertIn('## 适用边界与注意事项', prose)
            self.assertNotIn('原文证据（', prose)
            self.assertNotIn('A1：', prose)
            self.assertIn('<details>', appendix)
            self.assertIn('查看第 1 段原文依据', appendix)
            self.assertIn('A1：', appendix)
            for removed in ('伪造的原文句子', '不受支持的性能结果',
                            '未经证据门审阅的摘要', '未经证据门审阅的正文',
                            '未经证据门审阅的限制'):
                self.assertNotIn(removed, rendered)

    def test_v9_article_quality_failure_blocks_summary(self):
        self.collect()
        with mock.patch.object(research, 'SUMMARY_PROMPT_VERSION', batch.EVIDENCE_ARTICLE_PROMPT):
            def candidate(value):
                import re
                quote = re.search(r'^A1: ([^\n]+)',
                    self.client.calls[-1]['payload']['original_material'], re.M).group(1)
                value.clear()
                value['claims'] = [
                    {'section': section, 'kind': 'author_claim', 'text': section,
                     'evidence': [{'evidence_id': 'A1', 'quote': quote}]}
                    for section in ('overview', 'problem', 'method')]

            def review(value):
                candidate = self.client.calls[-1]['payload']['candidate']
                value['article_quality'] = 'fail'
                value['checks'] = [
                    {'claim_index': index, 'verdict': 'supported',
                     'evidence': [{**entry, 'verdict': 'supported'}
                                  for entry in claim['evidence']]}
                    for index, claim in enumerate(candidate['claims'])]

            self.client.research_mutator = candidate
            self.client.review_mutator = review
            result = self.run_research()

        self.assertEqual(result['status'], 'rejected')
        self.assertEqual(result['summary_paths'], [])

    def test_v9_short_source_can_pass_with_two_supported_sections(self):
        self.collect()
        with mock.patch.object(research, 'SUMMARY_PROMPT_VERSION', batch.EVIDENCE_ARTICLE_PROMPT):
            def candidate(value):
                import re
                quote = re.search(r'^A1: ([^\n]+)',
                    self.client.calls[-1]['payload']['original_material'], re.M).group(1)
                evidence = [{'evidence_id': 'A1', 'quote': quote}]
                value.clear()
                value['claims'] = [
                    {'section': 'overview', 'kind': 'author_claim',
                     'text': '作者说明这份材料的主要问题。', 'evidence': evidence},
                    {'section': 'method', 'kind': 'author_claim',
                     'text': '作者解释了处理步骤。', 'evidence': evidence}]

            def review(value):
                claims = self.client.calls[-1]['payload']['candidate']['claims']
                value['article_quality'] = 'pass'
                value['checks'] = [
                    {'claim_index': index, 'verdict': 'supported',
                     'evidence': [{**entry, 'verdict': 'supported'} for entry in claim['evidence']]}
                    for index, claim in enumerate(claims)]

            self.client.research_mutator = candidate
            self.client.review_mutator = review
            result = self.run_research()

        self.assertEqual(result['status'], 'complete', result)
        self.assertEqual(len(result['summary_paths']), 2)
        for relative in result['summary_paths']:
            body = (self.root / relative).read_text()
            self.assertIn('作者说明这份材料的主要问题。', body)
            self.assertIn('## 方法如何运作', body)

    def test_v9_failed_quality_review_gets_one_revision_and_replays_without_calls(self):
        self.collect()
        with mock.patch.object(research, 'SUMMARY_PROMPT_VERSION', batch.EVIDENCE_ARTICLE_PROMPT):
            def candidate(value):
                import re
                quote = re.search(r'^A1: ([^\n]+)',
                    self.client.calls[-1]['payload']['original_material'], re.M).group(1)
                value.clear()
                value['claims'] = [
                    {'section': section, 'kind': 'author_claim',
                     'text': {'overview': '导读说明来源引用与证据核对。',
                              'method': '作者保存来源引用，以便后续检查证据。',
                              'limits': '论文未提供本测试可核对的量化比较。'}[section],
                     'evidence': [{'evidence_id': 'A1', 'quote': quote}]}
                    for section in ('overview', 'method', 'limits')]

            def review(value):
                examined = self.client.calls[-1]['payload']['candidate']
                first = self.client.review_count == 1
                value['article_quality'] = 'fail' if first else 'pass'
                value['quality_issues'] = ['需要补充方法衔接。'] if first else []
                value['checks'] = [
                    {'claim_index': index, 'verdict': 'supported',
                     'evidence': [{**entry, 'verdict': 'supported'}
                                  for entry in claim['evidence']]}
                    for index, claim in enumerate(examined['claims'])]

            self.client.research_mutator = candidate
            self.client.review_mutator = review
            result = self.run_research()
            calls = len(self.client.calls)
            cached = self.run_research()

        self.assertEqual(result['status'], 'complete')
        self.assertEqual(result['items'][0]['revision_count'], 1)
        self.assertEqual(calls, 6)
        self.assertIn('previous_review', self.client.calls[2]['payload'])
        self.assertTrue(cached['cached'])
        self.assertEqual(len(self.client.calls), calls)
        self.assertEqual(result['summary_paths'], cached['summary_paths'])

    def test_v10_keeps_paragraphs_with_unsupported_missing_and_unmatched_quotes(self):
        self.collect()
        with mock.patch.object(research, 'SUMMARY_PROMPT_VERSION', batch.EVIDENCE_ARTICLE_WARN_PROMPT):
            def candidate(value):
                import re
                raw = self.client.calls[-1]['payload']['original_material']
                quote = re.search(r'^A1: ([^\n]+)', raw, re.M).group(1)
                valid = {'evidence_id': 'A1', 'quote': quote}
                value.clear()
                value['claims'] = [
                    {'section': 'overview', 'kind': 'author_claim',
                     'text': '导读保留：研究讨论来源引用与核对。', 'evidence': [valid]},
                    {'section': 'problem', 'kind': 'author_claim',
                     'text': '问题保留：审阅没有明确核对这一段。', 'evidence': [valid]},
                    {'section': 'method', 'kind': 'author_claim',
                     'text': '方法保留：这一机制尚无可定位引文。',
                     'evidence': [{'evidence_id': 'A1', 'quote': '不存在于原文的候选引文'}]},
                    {'section': 'results', 'kind': 'fact',
                     'text': '结果保留：模型没有提供引文。', 'evidence': []},
                    {'section': 'limits', 'kind': 'inference',
                     'text': '边界保留：审阅认为引文不支持该判断。', 'evidence': [valid]},
                ]

            def review(value):
                claims = self.client.calls[-1]['payload']['candidate']['claims']
                value['article_quality'] = 'pass'
                value['quality_issues'] = []
                value['checks'] = [
                    {'claim_index': index,
                     'verdict': 'unsupported' if index == 4 else 'supported',
                     'evidence': [{**entry, 'verdict': 'supported'}
                                  for entry in claim['evidence']]}
                    for index, claim in enumerate(claims) if index != 1]

            self.client.research_mutator = candidate
            self.client.review_mutator = review
            result = self.run_research()

        self.assertEqual(result['status'], 'complete')
        self.assertEqual(len(self.client.calls), 4)
        statuses = [claim['evidence_status'] for claim in result['items'][0]
                    ['evidence_projection']['claims']]
        self.assertEqual(statuses, ['supported', 'unchecked', 'unmatched', 'missing', 'unsupported'])
        for relative in result['summary_paths']:
            body = (self.root / relative).read_text()
            for paragraph in ('导读保留', '问题保留', '方法保留', '结果保留', '边界保留'):
                self.assertIn(paragraph, body)
            self.assertIn('## 证据提示', body)
            self.assertIn('未能在已采集原文中逐字定位', body)
            self.assertIn('独立审阅认为现有引文未能支持', body)
            self.assertIn('独立审阅未明确确认引文支持', body)
            self.assertIn('未在原文逐字定位', body)
            self.assertIn('不存在于原文的候选引文', body)

    def test_v10_coverage_revision_replays_into_insight_input(self):
        self.collect()
        with mock.patch.object(research, 'SUMMARY_PROMPT_VERSION', batch.EVIDENCE_ARTICLE_WARN_PROMPT):
            def candidate(value):
                import re
                quote = re.search(r'^A1: ([^\n]+)',
                    self.client.calls[-1]['payload']['original_material'], re.M).group(1)
                value.clear()
                value['claims'] = [
                    {'section': 'overview', 'kind': 'author_claim',
                     'text': '导读说明材料的研究问题。',
                     'evidence': [{'evidence_id': 'A1', 'quote': quote}]},
                    {'section': 'method', 'kind': 'author_claim',
                     'text': '方法解释如何保存来源引用。', 'evidence': []}]

            def review(value):
                claims = self.client.calls[-1]['payload']['candidate']['claims']
                first = self.client.review_count == 1
                value['article_quality'] = 'fail' if first else 'pass'
                value['quality_issues'] = ['缺少衔接解释。'] if first else []
                value['checks'] = [
                    {'claim_index': index, 'verdict': 'supported',
                     'evidence': [{**entry, 'verdict': 'supported'}
                                  for entry in claim['evidence']]}
                    for index, claim in enumerate(claims)]

            self.client.research_mutator = candidate
            self.client.review_mutator = review
            result = self.run_research()

        self.assertEqual(result['status'], 'complete')
        self.assertEqual(result['items'][0]['revision_count'], 1)
        self.assertEqual(len(result['summary_paths']), 2)
        import insight_inputs
        bundle = insight_inputs.prepare_codex_bundle(
            self.root, 'agent_memory', 'first', as_of='2035-01-01',
            lookback_days=3650, evidence_gated=True)
        self.assertEqual(len([source for source in bundle['sources']
                              if source['role'] == 'current']), 2)
        self.assertTrue(all('方法解释如何保存来源引用。' in source['summary_text']
                            for source in bundle['sources'] if source['role'] == 'current'))

    def test_v10_persistent_content_gap_still_blocks_summary(self):
        self.collect()
        with mock.patch.object(research, 'SUMMARY_PROMPT_VERSION', batch.EVIDENCE_ARTICLE_WARN_PROMPT):
            def candidate(value):
                value.clear()
                value['claims'] = [
                    {'section': 'overview', 'kind': 'author_claim',
                     'text': '只有导读，尚未解释方法。', 'evidence': []}]

            def review(value):
                value['article_quality'] = 'fail'
                value['quality_issues'] = ['缺少方法说明。']
                value['checks'] = []

            self.client.research_mutator = candidate
            self.client.review_mutator = review
            result = self.run_research()

        self.assertEqual(result['status'], 'rejected')
        self.assertEqual(result['summary_paths'], [])
        self.assertEqual({item['reason'] for item in result['items']},
                         {'article_quality_incomplete'})
        self.assertEqual(len(self.client.calls), 8)

    def test_frozen_v8_prunes_fake_missing_and_reviewer_rejected_evidence(self):
        self.collect()

        def candidate(value):
            import re
            raw = self.client.calls[-1]['payload']['original_material']
            quote = re.search(r'^A1: ([^\n]+)', raw, re.M).group(1)
            good = {'evidence_id': 'A1', 'quote': quote}
            value.clear()
            value.update(summary='跳过证据门槛的虚假摘要', body='虚构正文', limitations=['虚构局限'],
                claims=[
                    {'kind': 'fact', 'text': '合法保留观点', 'evidence': [
                        good, {'evidence_id': 'A1', 'quote': '不存在的原文'},
                        {'evidence_id': 'A999', 'quote': quote}]},
                    {'kind': 'fact', 'text': '应删除无证据观点', 'evidence': []},
                    {'kind': 'fact', 'text': '字面命中但审阅不支持', 'evidence': [good]},
                    {'kind': 'fact', 'text': '应删除全部引文错误的观点',
                     'evidence': [{'evidence_id': 'A1', 'quote': '原文中不存在的内容'}]},
                ])

        def review(value):
            value['checks'][2]['verdict'] = 'unsupported'
            value['notes'] = '虚构的审阅旁白不能进入报告'

        self.client.research_mutator = candidate
        self.client.review_mutator = review
        result = self.run_research()
        self.assertEqual(result['status'], 'complete')
        self.assertEqual(len(self.client.calls), 4)
        for relative in result['summary_paths']:
            rendered = (self.root / relative).read_text()
            self.assertIn('合法保留观点', rendered)
            self.assertEqual(rendered.count('原文证据（A1）'), 1)
            for removed in ('不存在的原文', 'A999', '虚假摘要', '虚构正文', '无证据观点',
                            '审阅不支持', '全部引文错误', '虚构局限', '虚构的审阅旁白'):
                self.assertNotIn(removed, rendered)
        self.assertTrue(self.run_research()['cached'])
        self.assertEqual(len(self.client.calls), 4)

    def test_v8_all_bad_evidence_drops_entire_item_without_summary(self):
        self.collect()

        def candidate(value):
            value.clear()
            value['body'] = '不可发布的兜底正文'
            value['claims'] = [{'kind': 'fact', 'text': '无依据的观点',
                'evidence': [{'evidence_id': 'A1', 'quote': '伪造的引文'}]}]

        self.client.research_mutator = candidate
        result = self.run_research()
        self.assertEqual(result['status'], 'rejected')
        self.assertEqual(result['summary_paths'], [])
        self.assertEqual({item['reason'] for item in result['items']}, {'no_verified_original_evidence'})
        self.assertEqual(len(self.client.calls), 4)
        self.assertTrue(self.run_research()['cached'])
        self.assertEqual(len(self.client.calls), 4)

    def test_v8_original_blocks_exclude_synthetic_headers_and_allow_only_whitespace_normalization(self):
        from batch_inputs import _section_material
        section = {'id': 'S1', 'title': 'SYNTHETIC TITLE', 'location': '#s',
                   'text': 'Reference starts here.\nA9: this is inside the source.  Text keeps Case.'}
        material, locators, sections, _, _ = _section_material([section], 4000)
        source = {'evidence': {'locators': locators, 'sections': sections}}
        evidence = [{'evidence_id': 'A1', 'quote': quote} for quote in (
            'Case.', 'case.', 'SYNTHETIC TITLE', 'A1:', 'starts   here. A9: this is inside')]
        raw = json.dumps({'claims': [{'kind': 'fact', 'text': '支持的事实', 'evidence': evidence}]})
        checked = json.dumps({'checks': [{'claim_index': 0, 'verdict': 'supported',
            'evidence': [{**quote, 'verdict': 'supported'} for quote in evidence]}]})
        projection = batch.evidence_projection(source, material, raw, checked)
        self.assertEqual(projection['claims'][0]['evidence'], [
            {'evidence_id': 'A1', 'quote': 'Case.'},
            {'evidence_id': 'A1', 'quote': 'starts here. A9: this is inside'},
        ])
        finished = {'result_policy': batch.EVIDENCE_POLICY,
                    'evidence_projection': projection, 'status': 'test_accepted'}
        self.assertEqual(batch.read_item_result(source, finished, raw, checked, material=material)[0]['claims'],
                         projection['claims'])
        # Historical presentation uses the frozen projection, regardless of
        # whether the original can still be obtained.
        self.assertEqual(batch.read_item_result({}, finished, raw, checked)[0]['claims'],
                         projection['claims'])
        projection['claims'][0]['text'] = '篡改'
        with self.assertRaises(store.OfflineError):
            batch.read_item_result(source, finished, raw, checked, material=material)

    def test_unsealed_old_version_refuses_live_generation_without_rewriting_saved_items(self):
        self.collect()
        with mock.patch.object(research, 'SUMMARY_PROMPT_VERSION', batch.ADVISORY_PROMPT):
            with self.assertRaises(store.SimulatedInterruption):
                self.run_research(fail_after='after_first_item')
        self.assertEqual(len(self.client.calls), 2)
        before = {path.relative_to(self.root): path.read_bytes()
                  for path in self.root.rglob('*') if path.is_file()}
        with self.assertRaisesRegex(store.OfflineError, '旧研究批次尚未封存'):
            research.run(self.root, self.config_path, 'first')
        self.member.assert_not_called()
        self.assertEqual(before, {path.relative_to(self.root): path.read_bytes()
                                  for path in self.root.rglob('*') if path.is_file()})

    def test_resuming_v4_batch_preserves_bound_prompt_and_notes(self):
        self.collect()
        with mock.patch.object(research, 'SUMMARY_PROMPT_VERSION', 'research-batch-v4'):
            first = self.run_research()
        self.assertEqual(first['status'], 'complete')
        config_path = self.root / 'reports/test/agent_memory/cycles/first/configs/research.yaml'
        paths = [config_path, *(self.root / path for path in first['summary_paths'])]
        before = {path: path.read_bytes() for path in paths}

        resumed = self.run_research()

        self.assertTrue(resumed['cached'])
        self.assertEqual(resumed['summary_paths'], first['summary_paths'])
        self.assertEqual(len(self.client.calls), 4)
        self.assertEqual({path: path.read_bytes() for path in paths}, before)

    @mock.patch.object(research, 'SUMMARY_PROMPT_VERSION', batch.ADVISORY_PROMPT)
    def test_review_rejection_is_recorded_without_blocking_summaries(self):
        self.collect()
        self.client.review_decisions = ['reject', 'reject']
        infer = self.client.infer

        def reply(model, instructions, input_text, **kwargs):
            response = infer(model, instructions, input_text, **kwargs)
            if 'candidate' in json.loads(input_text) and len(self.client.calls) == 4:
                response['text'] = '审阅只返回了自然语言说明。'
            return response

        self.client.infer = reply
        result = self.run_research()
        self.assertEqual(result['status'], 'complete')
        self.assertEqual(len(result['summary_paths']), 2)
        self.assertEqual([item['status'] for item in result['items']], ['summarized', 'summarized'])
        self.assertIn('审阅结论：reject', (self.root / result['summary_paths'][0]).read_text())
        self.assertIn('审阅只返回了自然语言说明。', (self.root / result['summary_paths'][1]).read_text())
        self.assertEqual(len(self.client.calls), 4)
        self.assert_research_only()

    @mock.patch.object(research, 'SUMMARY_PROMPT_VERSION', batch.ADVISORY_PROMPT)
    def test_partial_fields_and_review_add_per_claim_evidence_notes(self):
        self.collect()
        generated = {'summary': 98, 'body': '可阅读的概述', 'limitations': False,
                     'claims': [None, {'text': '待验证的第一条结论', 'kind': 'unknown'},
                                {'text': '引文未支持的第二条结论', 'evidence_ids': ['A1']},
                                {'text': '有依据的第三条结论', 'kind': 'fact', 'evidence_ids': 'A1'}]}
        checked = {'decision': {}, 'coverage_acknowledged': False,
                   'checks': [False, {'claim_index': '2', 'verdict': 'unsupported'},
                              {'claim_index': 3, 'verdict': 'supported', 'evidence_ids': ['A1']}],
                   'issues': [{'reason': '单独保留审阅意见。'}]}

        def infer(model, instructions, input_text, **kwargs):
            payload = json.loads(input_text)
            self.client.calls.append({'payload': payload})
            text = json.dumps(checked if 'candidate' in payload else generated, ensure_ascii=False)
            return {'model': model, 'text': '```json\n' + text + '\n```'}

        self.client.infer = infer
        result = self.run_research()
        self.assertEqual(result['status'], 'complete')
        self.assertEqual(result['completed_calls'], 4)
        for path in result['summary_paths']:
            summary = (self.root / path).read_text()
            self.assertIn('可阅读的概述', summary)
            self.assertIn('待验证的第一条结论\n\n> 证据提示：没有可定位的证据。', summary)
            self.assertIn('引文未支持的第二条结论\n\n> 证据提示：审阅指出所引证据未支持该结论。', summary)
            self.assertIn('有依据的第三条结论\n\n## 独立审阅意见', summary)
            self.assertIn('单独保留审阅意见。', summary)
        self.assertEqual(self.run_research()['summary_paths'], result['summary_paths'])
        self.assertEqual(len(self.client.calls), 4)

    def test_wrong_overall_generation_shape_fails_before_review(self):
        self.collect()
        self.client.infer = mock.Mock(return_value={'model': 'fixture-research', 'text': '[]'})
        result = self.run_research()
        self.assertEqual(result['status'], 'failed')
        self.assertEqual(result['summary_paths'], [])
        self.assertEqual(result['completed_calls'], 2)
        self.assertEqual(self.client.infer.call_count, 2)

    def test_missing_collection_and_empty_collection_do_not_construct_membership_client(self):
        with self.assertRaisesRegex(store.OfflineError, '请先执行'):
            research.run(self.root, self.config_path, 'first')
        self.member.assert_not_called()
        snapshot = {'schema_version': 1, 'mode': 'cycle_discovery_test', 'topic': 'agent_memory',
                    'cycle_id': 'first', 'status': 'complete', 'candidates': [], 'deferred': []}
        with mock.patch.object(cycle.discovery, 'discover', return_value=snapshot):
            collection = cycle.collect_originals(self.root, self.config_path, 'first', fetcher=self.fetcher)
        self.assertEqual(collection['status'], 'empty')
        result = research.run(self.root, self.config_path, 'first')
        self.assertEqual(result['status'], 'empty')
        self.assertEqual(result['model_calls'], 0)
        self.assertFalse((self.root / 'summary').exists())
        self.member.assert_not_called()
        self.assertEqual(self.client.calls, [])

    def test_interrupted_research_resumes_completed_item_without_new_fetch_or_duplicate_calls(self):
        self.collect()
        with self.assertRaises(store.SimulatedInterruption):
            self.run_research(fail_after='after_first_item')
        self.assertEqual(len(self.client.calls), 2)
        result = self.run_research()
        self.assertEqual(result['status'], 'complete')
        self.assertEqual(len(self.client.calls), 4)
        self.assertEqual(len(result['summary_paths']), 2)
        self.assert_research_only()

    def test_human_summary_edit_is_preserved_and_stops_before_new_model_calls(self):
        self.collect()
        result = self.run_research()
        path = self.root / result['summary_paths'][0]
        path.write_text(path.read_text() + '\n人工笔记：保留这个判断。\n')
        annotated = path.read_bytes()
        with self.assertRaises(store.OfflineError):
            research.run(self.root, self.config_path, 'first')
        self.member.assert_not_called()
        self.assertEqual(path.read_bytes(), annotated)
        self.assertEqual(len(self.client.calls), 4)

    def test_changed_original_is_rejected_before_model_or_account_access(self):
        collection = self.collect()
        path = self.root / collection['records'][0]['original_markdown_path']
        path.write_text(path.read_text() + '\n人工原文批注。\n')
        changed = path.read_bytes()
        with self.assertRaises(store.OfflineError):
            research.run(self.root, self.config_path, 'first')
        self.member.assert_not_called()
        self.assertEqual(self.client.calls, [])
        self.assertEqual(path.read_bytes(), changed)

    def test_preexisting_unbound_summary_stops_before_calls_and_is_preserved(self):
        collection = self.collect()
        path = self.root / ('summary/agent_memory/first/' + collection['records'][0]['key'] + '.md')
        path.parent.mkdir(parents=True)
        path.write_text('# 我的人工研究笔记\n')
        with self.assertRaisesRegex(store.OfflineError, '人工文件'):
            self.run_research()
        self.assertEqual(path.read_text(), '# 我的人工研究笔记\n')
        self.assertEqual(self.client.calls, [])
        self.member.assert_not_called()

    def test_interrupted_export_checks_unbound_markdown_before_processing_pending_source(self):
        collection = self.collect()
        with self.assertRaises(store.SimulatedInterruption):
            self.run_research(fail_after='after_first_item')
        self.assertEqual(len(self.client.calls), 2)
        base = 'reports/test/agent_memory/research-batches/first'
        record = collection['records'][0]
        prefix = '%s/items/%s/' % (base, record['key'])
        manifest = store.checked_yaml(self.root, base + '/manifest.yaml')
        result = store.checked_yaml(self.root, prefix + 'result.yaml')
        candidate = store.checked_yaml(self.root, prefix + 'candidate.yaml')['candidate']
        _, research_result, review = research._approved_material(self.root, base, result)
        original = research._render_summary(manifest, candidate, research_result, review, result,
                                            record['original_markdown_path'], 'first')
        path = self.root / ('summary/agent_memory/first/' + record['key'] + '.md')
        path.parent.mkdir(parents=True)
        path.write_text(original + '\n人工补充：保留这个判断。\n')
        modified = path.read_bytes()
        self.assertFalse((self.root / (prefix + 'summary.yaml')).exists())
        with self.assertRaisesRegex(store.OfflineError, '未绑定总结已被人工修改'):
            research.run(self.root, self.config_path, 'first')
        self.member.assert_not_called()
        with self.assertRaisesRegex(store.OfflineError, '未绑定总结已被人工修改'):
            self.run_research()
        self.assertEqual(len(self.client.calls), 2)
        self.assertEqual(path.read_bytes(), modified)
        # An intact interrupted export can resume, bind the existing Markdown,
        # and process only the other source.
        path.write_text(original)
        resumed = self.run_research()
        self.assertEqual(resumed['status'], 'complete')
        self.assertEqual(len(self.client.calls), 4)
        self.assertTrue((self.root / (prefix + 'summary.yaml')).is_file())

    @mock.patch.object(research, 'SUMMARY_PROMPT_VERSION', batch.ADVISORY_PROMPT)
    def test_interrupted_named_export_reuses_the_same_markdown(self):
        self.collect()
        save_yaml = store.save_yaml

        def interrupt_binding(root, relative, value):
            if relative.endswith('/summary.yaml'):
                raise store.SimulatedInterruption('fixture interrupted before summary binding')
            return save_yaml(root, relative, value)

        with mock.patch.object(store, 'save_yaml', side_effect=interrupt_binding):
            with self.assertRaises(store.SimulatedInterruption):
                self.run_research()
        (path,) = list((self.root / 'summary' / 'agent_memory').glob('*/*.md'))
        payload = path.read_bytes()
        self.assertTrue(path.stem.startswith('保存引用为何有助于核对~'))
        self.assertEqual(len(self.client.calls), 4)

        path.write_bytes(payload + b'\nmanual edit\n')
        with self.assertRaisesRegex(store.OfflineError, '未绑定总结已被人工修改'):
            self.run_research()
        path.write_bytes(payload)
        result = self.run_research()
        self.assertIn(path.relative_to(self.root).as_posix(), result['summary_paths'])
        self.assertEqual(path.read_bytes(), payload)
        self.assertEqual(len(self.client.calls), 4)


if __name__ == '__main__':
    unittest.main()
