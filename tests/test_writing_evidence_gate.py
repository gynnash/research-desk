"""Offline deterministic and semantic evidence filtering for new Writing."""
from pathlib import Path
import sys
import unittest
from unittest.mock import Mock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import offline as store
import writing_member as member
import writing_results as results


class WritingEvidenceGate(unittest.TestCase):
    def setUp(self):
        def source(source_id, first, second, policy='original_body_v1'):
            path = 'collection/agent_memory/cycle/items/%s/original.md' % source_id
            return {'id': source_id, 'origin': 'reviewed_research', 'source_paths': [path],
                    'quote_source_policy': policy,
                    'original_excerpts': [{'text': v, 'archive_path': path, 'archive_sha256': 'a' * 64}
                                          for v in (first, second)]}

        self.evidence = [source('R1', 'The source\nshows one finding.', 'A separate source segment.'),
                         source('R2', 'The model has eight layers.', 'Another semantic detail.'),
                         source('R3', 'Unproven archive wrapper.', 'Other', 'legacy')]

    def test_filters_bad_quotes_and_unverified_prose_before_review(self):
        valid = {'source_id': 'R1', 'quote': 'The source shows one finding.'}
        second = {'source_id': 'R2', 'quote': 'The model has eight layers.'}
        claim = {'kind': 'author_claim', 'text': 'One finding.',
                 'citations': [valid, second, {'source_id': 'R1', 'quote': second['quote']},
                               {'source_id': 'R1', 'quote': 'finding. A separate'},
                               {'source_id': 'R3', 'quote': 'Unproven archive wrapper.'}]}
        candidate = results.normalize_quoted(
            {'title': 'model title', 'summary': 'model summary', 'limitations': ['model limitation'],
             'sections': [{'heading': 'model heading', 'paragraphs': [claim,
                 {'kind': 'fact', 'text': 'fabricated', 'evidence_ids': ['R1']},
                 {**claim, 'text': 'Untrusted [link](https://example.org)'}]}]},
            'approved title', self.evidence)
        self.assertEqual(candidate['title'], 'approved title')
        self.assertEqual(candidate['summary'], '')
        self.assertEqual(candidate['limitations'], [])
        self.assertEqual(candidate['sections'], [{'heading': '', 'paragraphs': [{
            'kind': 'author_claim', 'text': 'One finding.', 'citations': [valid, second],
            'evidence_ids': ['R1', 'R2']}]}])
        def check(index, verdict):
            return {'section_index': 0, 'paragraph_index': 0, 'citation_index': index, 'verdict': verdict}

        after = results.finalize_quoted(candidate, {'checks': [check(0, 'supported'), check(1, 'unsupported')]})
        self.assertEqual(after['sections'][0]['paragraphs'][0]['citations'], [valid])
        self.assertEqual(results.finalize_quoted(candidate, {'checks': [check(0, 'supported'),
            check(0, 'unsupported')]})['sections'], [])
        self.assertEqual(results.finalize_quoted(candidate, {'checks': []})['sections'], [])

    def test_legacy_advisory_keeps_prior_proof_representation(self):
        self.assertTrue(results.enabled({'result_policy': results.POLICY}))
        self.assertFalse(results.quote_policy({'result_policy': results.POLICY}))
        self.assertTrue(results.quote_policy({'result_policy': results.QUOTE_POLICY}))
        self.assertEqual(results.normalize({'summary': 'Frozen text.'}, 'Historical')['summary'], 'Frozen text.')

    def test_old_unfinished_manifest_cannot_spend_on_a_new_generation(self):
        client = Mock()
        with patch.object(member, '_active'):
            with self.assertRaisesRegex(store.OfflineError, '仅可复用历史响应'):
                member._call(Path('.'), 'unused', [], client,
                    {'result_policy': results.POLICY, 'fingerprint': 'old'}, {},
                    {}, 'outline', 'writing', 0, {}, None, 0, 100)
        client.infer.assert_not_called()
