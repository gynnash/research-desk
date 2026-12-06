"""Standalone collection archives fictional originals without contacting models."""

import copy
from datetime import datetime, timezone
from http.client import IncompleteRead
import json
from pathlib import Path
import sys
from unittest import mock
import unittest
from urllib.parse import urlencode

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import archive
import membership
import offline as store
from sources import SourceError
import writing
import test_cycle as cycle_fixtures
from test_blog_archive_discovery import (Fetcher, HUGGINGFACE_SOURCE, SEARCH_SNIPPET,
                                         huggingface_query, search_results)
from test_fulltext_review import FulltextFetcher


REAL_DISCOVER = cycle_fixtures.importlib.import_module('cycle_discovery').discover


class FixedClock(datetime):
    @classmethod
    def now(cls, tz=None):
        value = cls(2026, 10, 31, 12, tzinfo=timezone.utc)
        return value.astimezone(tz) if tz else value.replace(tzinfo=None)


class CollectionFetcher(FulltextFetcher):
    def __init__(self):
        super().__init__()
        self.blog_tail = 'The final fictional paragraph must survive full collection.'
        long_body = ('This fictional public article explains source retrieval and memory boundaries. ' * 80)
        self.blog = self.blog.replace('</article>', '<p>' + long_body + self.blog_tail + '</p></article>')

    def fetch(self, url):
        if 'arxiv.org/abs/' in url:
            self.calls.append(url)
            text = (cycle_fixtures.REPOSITORY /
                    'workflows/test/example-topic/fixtures/collection/arxiv-abstract.html').read_text()
            return {'url': url, 'requested_url': url, 'content_type': 'text/html',
                    'status': 200, 'redirects': [], 'text': text,
                    'sha256': store.digest(text.encode())}
        if url.rstrip('/') == 'https://www.letta.com/blog':
            self.calls.append(url)
            text = (cycle_fixtures.REPOSITORY /
                    'workflows/test/example-topic/fixtures/collection/blog-list.html').read_text()
            return {'url': url, 'requested_url': url, 'content_type': 'text/html',
                    'status': 200, 'redirects': [], 'text': text,
                    'sha256': store.digest(text.encode())}
        return super().fetch(url)


class CollectionOnly(unittest.TestCase):
    fake_research = cycle_fixtures.ResearchInsightCycle.fake_research
    fake_insight = cycle_fixtures.ResearchInsightCycle.fake_insight

    def setUp(self):
        # Existing cycle fixtures create only disposable files and prohibit
        # socket use; their model stubs are replaced by hard failure guards.
        cycle_fixtures.ResearchInsightCycle.setUp(self)
        self.config.update(archive=True, window={'mode': 'rolling', 'days': 60},
                           reading={'mode': 'full_text_required',
                                    'paper_max_chars': 200000, 'blog_max_chars': 200000})
        self.config_path.write_text(yaml.safe_dump(self.config, allow_unicode=True, sort_keys=False))
        self.discovery.side_effect = REAL_DISCOVER
        self.fetcher = CollectionFetcher()
        self.research_run.side_effect = AssertionError('Research must not run during collection')
        self.insight_run.side_effect = AssertionError('Insight must not run during collection')
        self.member_client = mock.patch.object(membership, 'MembershipClient',
            side_effect=AssertionError('Collection must not instantiate membership')).start()
        self.writer = mock.patch.object(writing, 'run',
            side_effect=AssertionError('Writing must not run during collection')).start()
        mock.patch.object(self.cycle, 'datetime', FixedClock).start()

    def collect(self, identifier='first', **kwargs):
        return self.cycle.collect_originals(self.root, self.config_path, identifier,
                                            fetcher=self.fetcher, **kwargs)

    def assert_no_models(self):
        self.member_client.assert_not_called()
        self.research_run.assert_not_called()
        self.insight_run.assert_not_called()
        self.writer.assert_not_called()
        self.client.infer.assert_not_called()

    def read_candidate(self, record):
        return store.checked_yaml(self.root, record['candidate_path'])['candidate']

    def test_real_discovery_to_two_complete_original_archives_without_model_contact(self):
        receipt = self.collect()
        self.assertEqual(receipt['status'], 'collected')
        self.assertEqual(len(receipt['records']), 2)
        self.assertEqual(receipt['model_calls'], 0)
        self.assertFalse(receipt['production_accepted'])
        self.assert_no_models()
        self.assertTrue(any('search_query=' in url for url in self.fetcher.calls))
        self.assertTrue(any('/html/' in url for url in self.fetcher.calls))
        for record in receipt['records']:
            self.assertEqual(record['coverage'], 'full_text')
            expected = 'collection/custom-topic/first/items/%s/original' % record['key']
            self.assertEqual(record['original_path'], expected + '.yaml')
            self.assertEqual(record['original_markdown_path'], expected + '.md')
            self.assertNotIn('> TEST', (self.root / record['original_markdown_path']).read_text())
            candidate = self.read_candidate(record)
            restored, material, snapshot = archive.load(self.root, candidate)
            self.assertEqual(restored, candidate)
            self.assertFalse(candidate['evidence']['truncated'])
            self.assertEqual(candidate['evidence']['selected_chars'], candidate['evidence']['total_chars'])
            self.assertEqual(record['original_path'], candidate['archive']['path'])
            if candidate['kind'] == 'blog':
                self.assertIn(self.fetcher.blog_tail, material)
                self.assertIn(self.fetcher.blog_tail, (self.root / record['original_markdown_path']).read_text())
            self.assertEqual(store.digest(material.encode()), candidate['evidence']['evidence_sha256'])
        index = store.checked_yaml(self.root, receipt['collection_manifest_path'])
        self.assertEqual(index['mode'], 'collection_index')
        self.assertEqual(index['topic'], 'custom-topic')
        self.assertEqual(index['cycle_id'], 'first')
        self.assertEqual(index['records'], receipt['records'])
        self.assertEqual(index['receipt_path'], 'reports/test/custom-topic/cycles/first/collection.yaml')
        self.assertEqual(index['receipt_sha256'], store.digest((self.root / index['receipt_path']).read_bytes()))
        self.assertFalse((self.root / 'sources/originals').exists())
        batch = self.root / 'reports/test/custom-topic/research-batches/first'
        self.assertFalse((batch / 'manifest.yaml').exists())
        self.assertFalse((batch / 'events').exists())
        self.assertFalse(list(batch.glob('items/*/report.md')))
        self.assertFalse(list(batch.glob('items/*/result.yaml')))
        self.assertFalse(list(batch.glob('items/*/original.*')))

    def test_huggingface_search_archives_only_the_dated_community_original(self):
        self.config['discovery']['sources'] = [HUGGINGFACE_SOURCE]
        self.config_path.write_text(yaml.safe_dump(self.config))
        query = huggingface_query('memory', self.config['discovery']['max_candidates'])
        path = '/blog/fixture-lab/source-retrieval'
        url = 'https://huggingface.co' + path
        body = 'This fictional Hugging Face article describes memory retrieval controls. ' * 110
        tail = 'This concluding sentence comes from the original only.'
        html = ('<script type="application/ld+json">{"@type":"SocialMediaPosting",'
                '"url":"%s","datePublished":"2026-10-15T12:00:00Z"}</script>'
                '<h1>Fictional community article</h1><div class="blog-content prose">'
                '<p>%s%s</p></div>') % (url, body, tail)
        self.fetcher = Fetcher({query: search_results(path + '?match=memory#details'), url: ('text/html', html)})

        receipt = self.collect()

        self.assertEqual(receipt['status'], 'collected')
        self.assertEqual(receipt['model_calls'], 0)
        self.assert_no_models()
        self.assertEqual(self.fetcher.calls, [query, url])
        self.assertEqual(len(receipt['records']), 1)
        record = receipt['records'][0]
        self.assertEqual(record['coverage'], 'full_text')
        candidate, material, snapshot = archive.load(self.root, self.read_candidate(record))
        self.assertEqual(candidate['metadata']['source_url'], url)
        self.assertEqual(candidate['metadata']['published_at'], '2026-10-15')
        self.assertEqual(snapshot['source']['adapter'], 'rss')
        self.assertNotIn('feed_metadata', snapshot['source'])
        self.assertEqual(snapshot['record']['body_text'], body + tail)
        self.assertEqual([response['url'] for response in snapshot['responses']], [url])
        self.assertIn(tail, material)
        for key in ('original_path', 'original_markdown_path'):
            original = (self.root / record[key]).read_text()
            self.assertIn(tail, original)
            self.assertNotIn(SEARCH_SNIPPET, original)

    def test_hackernews_collection_uses_original_dates_and_one_shared_source_quota(self):
        source = yaml.safe_load((cycle_fixtures.REPOSITORY / 'config/hackernews.yaml').read_text())
        self.config['discovery'].update(sources=[source])
        self.config_path.write_text(yaml.safe_dump(self.config))
        topics_path = self.root / self.config['topics_file']
        topics = yaml.safe_load(topics_path.read_text())
        topics['topics']['custom-topic']['keywords'] = ['memory', 'retrieval']
        topics_path.write_text(yaml.safe_dump(topics))

        start = int(datetime(2026, 9, 1, 12, tzinfo=timezone.utc).timestamp())
        end = int(FixedClock.now(timezone.utc).timestamp())
        story_time = int(datetime(2026, 10, 30, tzinfo=timezone.utc).timestamp())
        headline = 'Memory retrieval according to a fictional HN submission'

        def query(keyword):
            return source['entry_url'] + '?' + urlencode({
                'query': keyword, 'tags': 'story', 'hitsPerPage': self.config['discovery']['max_candidates'],
                'numericFilters': 'created_at_i>=%s,created_at_i<%s' % (start, end),
            })

        def story(identifier, url, **fields):
            return {'objectID': str(identifier), 'url': url, 'title': headline,
                    'story_text': SEARCH_SNIPPET, 'created_at_i': story_time, '_tags': ['story'], **fields}

        def results(*hits):
            return 'application/json', json.dumps({'hits': hits})

        body = 'This fictional original examines memory retrieval and source evidence. ' * 110
        tail = 'The final paragraph came from the publisher.'

        def article(date=None):
            publication = '<meta property="article:published_time" content="%s">' % date if date else ''
            publication += '<meta property="article:modified_time" content="Fri, 30 Oct 2026 12:00:00 GMT">'
            return ('text/html', '%s<h1>Memory retrieval from the publisher</h1><article><p>%s%s</p></article>'
                    % (publication, body, tail))

        first, second = query('memory'), query('retrieval')
        original = 'https://www.anthropic.com/engineering/fixture-memory'
        other = 'https://www.letta.com/blog/fixture-retrieval'
        old = 'https://honcho.dev/fixture-old'
        undated = 'https://honcho.dev/fixture-undated'
        broken = 'https://honcho.dev/fixture-incomplete-response'
        discussion = 'https://news.ycombinator.com/item?id='
        _, letta_article = article('2026-10-15')
        letta_article += ('<script type="application/ld+json">{"@type":"Article",'
                          '"dateModified":"Fri, 23 Oct 2026 12:00:00 GMT"}</script>')
        self.fetcher = Fetcher({
            first: results(story(101, original + '?utm_source=hn#details'), story(111, broken), story(102, old),
                           story(103, undated), story(104, discussion + '104'), story(105, None),
                           story(106, 'http://honcho.dev/fixture-insecure'),
                           story(107, 'https://example.org/fixture-unapproved'),
                           story(108, 'https://honcho.dev/fixture-comment', parent_id=101),
                           story(109, 'https://honcho.dev/fixture-late', created_at_i=end),
                           story(110, 'https://huggingface.co/fixture-lab/fixture-model')),
            second: results(story(201, original + '?fbclid=tracking'), story(202, other)),
            original: article('2026-10-20'), other: ('text/html', letta_article),
            old: article('2026-08-31'), undated: article(), broken: IncompleteRead(b'<html'),
        })

        receipt = self.collect()

        self.assertEqual((receipt['status'], receipt['discovery_status'], receipt['model_calls']),
                         ('collected', 'partial', 0))
        self.assert_no_models()
        self.assertEqual(self.fetcher.calls[:2], [first, second])
        self.assertCountEqual(self.fetcher.calls[2:], [original, old, undated, broken, other])
        self.assertEqual([item['source_url'] for item in receipt['records']], [original])
        record = receipt['records'][0]
        self.assertEqual(record['coverage'], 'full_text')
        candidate, material, archived = archive.load(self.root, self.read_candidate(record))
        self.assertEqual(candidate['metadata']['published_at'], '2026-10-20')
        self.assertEqual(archived['source']['adapter'], 'rss')
        self.assertEqual(archived['record']['body_text'], body + tail)
        self.assertEqual([response['url'] for response in archived['responses']], [original])
        self.assertIn(tail, material)
        for key in ('original_path', 'original_markdown_path'):
            content = (self.root / record[key]).read_text()
            self.assertIn(tail, content)
            self.assertNotIn(headline, content)
            self.assertNotIn(SEARCH_SNIPPET, content)
            self.assertNotIn(discussion, content)

        base = 'reports/test/custom-topic/cycles/first/'
        discovery = store.checked_yaml(self.root, base + 'discovery.yaml')
        status, = discovery['source_status']
        self.assertEqual((status['id'], status['adapter']), ('hackernews', 'hackernews'))
        self.assertEqual((status['discovered'], status['inspected'], status['eligible'], status['selected']),
                         (5, 5, 2, 1))
        self.assertEqual(status['rejected_search_hits'], 7)
        self.assertFalse(status['complete_window'])
        linked_stories = status.pop('linked_stories')
        self.assertEqual({item['url']: item['stories'] for item in linked_stories}, {
            original: [discussion + '101', discussion + '201'], old: [discussion + '102'],
            undated: [discussion + '103'], broken: [discussion + '111'], other: [discussion + '202'],
        })
        self.assertNotIn(discussion, repr(discovery))
        deferred = {item['url']: item for item in discovery['deferred']}
        self.assertEqual({url: item['reason'] for url, item in deferred.items()}, {
            old: 'outside_window', undated: 'unknown_publication_date', broken: 'article_failed',
            other: 'per_source_limit',
        })
        self.assertEqual(deferred[other]['source']['adapter'], 'letta')
        self.assertEqual(deferred[other]['source_id'], 'hackernews')
        selection = store.checked_yaml(self.root, base + 'selection.yaml')
        self.assertEqual([(item['url'], item['reason']) for item in selection['pending']],
                         [(other, 'cycle_capacity')])

    def test_hackernews_arxiv_link_is_resolved_to_and_archived_at_one_version(self):
        source = yaml.safe_load((cycle_fixtures.REPOSITORY / 'config/hackernews.yaml').read_text())
        self.config['discovery']['sources'] = [source]
        self.config_path.write_text(yaml.safe_dump(self.config))
        story_time = int(datetime(2026, 10, 20, tzinfo=timezone.utc).timestamp())
        self.fetcher.fetch_json = mock.Mock(side_effect=lambda url: {'url': url, 'json': {'hits': [{
            'objectID': '301', 'url': 'https://arxiv.org/pdf/2610.01234.pdf',
            'created_at_i': story_time, '_tags': ['story'],
        }]}})

        receipt = self.collect()

        record, = receipt['records']
        candidate, _, archived = archive.load(self.root, self.read_candidate(record))
        pinned_url = 'https://arxiv.org/abs/2610.01234v2'
        self.assertEqual(archived['source']['url'], pinned_url)
        self.assertEqual(candidate['metadata']['source_version'], 'v2')
        self.assertEqual(candidate['evidence']['coverage'], 'full_text')
        self.assert_no_models()

        # A redirect to another version must fail before any full-text fetch.
        redirected = mock.Mock()
        redirected.fetch.return_value = self.fetcher.fetch(pinned_url)
        requested = dict(archived['source'], url='https://arxiv.org/abs/2610.01234v1')
        with self.assertRaisesRegex(SourceError, 'does not match requested paper/version'):
            self.cycle.common.fetch_candidate(self.root, self.config, requested, redirected)
        self.assertEqual(redirected.fetch.call_count, 1)
        redirected.fetch_pdf.assert_not_called()
        redirected.fetch.return_value['url'] = requested['url']
        with self.assertRaisesRegex(SourceError, 'arXiv abstract version mismatch'):
            self.cycle.common.fetch_candidate(self.root, self.config, requested, redirected)
        redirected.fetch_pdf.assert_not_called()

    def test_cached_collection_uses_no_http_and_human_modified_original_is_not_replaced(self):
        first = self.collect()
        before = {p.relative_to(self.root): p.read_bytes()
                  for p in self.root.rglob('*') if p.is_file()}
        self.fetcher.calls.clear()
        self.fetcher.fetch = mock.Mock(side_effect=AssertionError('Cached collection must not fetch'))
        self.fetcher.fetch_pdf = mock.Mock(side_effect=AssertionError('Cached collection must not fetch PDF'))
        cached = self.collect()
        self.assertTrue(cached['cached'])
        self.assertEqual(cached['records'], first['records'])
        self.assertEqual(before, {p.relative_to(self.root): p.read_bytes()
                                  for p in self.root.rglob('*') if p.is_file()})
        target = self.root / first['records'][0]['original_markdown_path']
        target.write_text(target.read_text() + '\nMy annotation must survive.\n')
        modified = target.read_bytes()
        with self.assertRaises(store.OfflineError):
            self.collect()
        self.assertEqual(target.read_bytes(), modified)
        self.fetcher.fetch.assert_not_called()
        self.fetcher.fetch_pdf.assert_not_called()
        self.assert_no_models()

    def test_oversized_paper_is_skipped_while_blog_is_archived(self):
        self.config['reading']['paper_max_chars'] = 2000
        self.fetcher.body *= 4
        self.config_path.write_text(yaml.safe_dump(self.config))
        receipt = self.collect()
        self.assertEqual(receipt['status'], 'collected')
        self.assertEqual(receipt['skipped_papers'], 1)
        self.assertNotIn('source_failures', receipt)
        paper = store.checked_yaml(self.root,
            'reports/test/custom-topic/cycles/first/selection.yaml')['skipped'][0]
        self.assertEqual((paper['source']['kind'], paper['reason']), ('paper', 'paper_input_too_large'))
        self.assertEqual([self.read_candidate(record)['kind'] for record in receipt['records']], ['blog'])
        self.assertTrue(self.collect()['cached'])
        self.assert_no_models()

    def test_modified_collection_index_is_preserved_without_network_repair(self):
        receipt = self.collect()
        index_path = self.root / receipt['collection_manifest_path']
        index_path.write_text(index_path.read_text() + '\n# My collection annotation\n')
        modified = index_path.read_bytes()
        self.fetcher.calls.clear()
        self.fetcher.fetch = mock.Mock(side_effect=AssertionError('Collection index must not trigger HTTP'))
        with self.assertRaises(store.OfflineError):
            self.collect()
        self.assertEqual(index_path.read_bytes(), modified)
        self.fetcher.fetch.assert_not_called()
        self.assert_no_models()

    def test_interrupted_collection_resumes_existing_original_and_fetches_only_remaining(self):
        with self.assertRaises(store.SimulatedInterruption):
            self.collect(fail_after='after_first_original')
        base = self.root / 'reports/test/custom-topic/research-batches/first/items'
        plans = sorted(base.glob('*/candidate.yaml'))
        self.assertEqual(len(plans), 1)
        first = store.checked_yaml(self.root, plans[0].relative_to(self.root))['candidate']
        saved = {relative: (self.root / relative).read_bytes() for relative in
                 (first['archive']['path'], first['archive']['markdown_path'])}
        self.fetcher.calls.clear()
        receipt = self.collect()
        self.assertEqual(len(receipt['records']), 2)
        selected = next(self.read_candidate(record) for record in receipt['records']
                        if record['source_id'] == first['source_id'])
        self.assertEqual(selected, first)
        self.assertEqual(saved, {relative: (self.root / relative).read_bytes() for relative in saved})
        self.assertTrue(self.fetcher.calls)
        self.assertFalse(any('arxiv.org' in url for url in self.fetcher.calls))
        self.assertTrue(all('letta.com' in url for url in self.fetcher.calls))
        self.assert_no_models()

    def test_prior_selected_url_alias_and_arxiv_new_version_are_not_collected_again(self):
        self.collect()
        snapshot = copy.deepcopy(store.checked_yaml(self.root,
            'reports/test/custom-topic/cycles/first/discovery.yaml'))
        snapshot['cycle_id'] = 'second'
        for item in snapshot['candidates']:
            metadata = item['metadata']
            if item['kind'] == 'paper':
                metadata.update(source_url='https://arxiv.org/pdf/2610.01234v3.pdf?utm_source=alias',
                                source_version='v3')
            else:
                metadata['source_url'] += '?utm_source=alias'
            item['identity_keys'] = store.identities(metadata)
            item['source']['url'] = metadata['source_url']
        self.discovery.side_effect = lambda *args, **kwargs: copy.deepcopy(snapshot)
        self.fetcher.calls.clear()
        second = self.collect('second')
        self.assertEqual(second['status'], 'empty')
        self.assertEqual(second['records'], [])
        self.assertEqual(self.fetcher.calls, [])
        self.assert_no_models()

    def test_disabled_topic_stops_before_fetch_or_output(self):
        path = self.root / 'config/research_topics.yaml'
        topics = yaml.safe_load(path.read_text())
        topics['topics']['custom-topic']['enabled'] = False
        path.write_text(yaml.safe_dump(topics))
        before = {p.relative_to(self.root): p.read_bytes()
                  for p in self.root.rglob('*') if p.is_file()}
        with self.assertRaises(store.OfflineError):
            self.collect()
        self.assertEqual(self.fetcher.calls, [])
        self.assertEqual(before, {p.relative_to(self.root): p.read_bytes()
                                  for p in self.root.rglob('*') if p.is_file()})
        self.assert_no_models()


if __name__ == '__main__':
    unittest.main()
