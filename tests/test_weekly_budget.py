"""Offline fixtures for the workbench-wide scheduled occurrence cap."""
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import batch
import offline as store
import weekly_budget as weekly


SLOT = '20261123-0900'
PAIR_A = ('agent_memory', 'agent_memory-' + SLOT)
PAIR_B = ('world-model', 'world-model-' + SLOT)


class WeeklyOccurrenceBudget(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name).resolve()

    def counts(self, pair=PAIR_A):
        return weekly.snapshot(self.root, *pair)['reserved_calls']

    def test_combined_hard_cap_restart_and_new_occurrence(self):
        weekly.bind(self.root, SLOT, [PAIR_A, PAIR_B], run_id='123')
        with batch.global_budget_lock(self.root):
            for number in range(498):
                weekly.reserve(self.root, *PAIR_A, 'research', 'fixture-%s' % number)
            weekly.reserve(self.root, *PAIR_B, 'insight', 'fixture-request-a')
            self.assertEqual(self.counts(PAIR_B), 499)
            weekly.reserve(self.root, *PAIR_B, 'insight', 'fixture-request-b')
            self.assertEqual(self.counts(), 500)
        # A new process or GitHub rerun uses the same files, not a fresh counter.
        self.assertEqual(weekly.occurrence_for_run(self.root, '123'), (SLOT, [PAIR_A, PAIR_B]))
        weekly.bind(self.root, SLOT, [PAIR_A, PAIR_B], run_id='456')
        with batch.global_budget_lock(self.root):
            with self.assertRaisesRegex(weekly.Cutoff, weekly.CODE):
                weekly.reserve(self.root, *PAIR_A, 'research', 'refused-501')
        self.assertEqual(self.counts(), 500)
        next_slot = '20261130-0900'
        next_pair = ('agent_memory', 'agent_memory-' + next_slot)
        weekly.bind(self.root, next_slot, [next_pair], run_id='789')
        self.assertEqual(self.counts(next_pair), 0)
        self.assertEqual(self.counts(), 500)

    def test_retained_old_ledger_counts_but_orphan_reservation_cannot_resend(self):
        with patch.object(batch, 'cycle_request_usage', return_value={'total': 42}):
            weekly.bind(self.root, SLOT, [PAIR_A], run_id='123')
        with batch.global_budget_lock(self.root):
            weekly.reserve(self.root, *PAIR_A, 'research', 'unknown-review:0')
            with self.assertRaisesRegex(store.OfflineError, '不自动重发'):
                weekly.reserve(self.root, *PAIR_A, 'research', 'unknown-review:0')
        self.assertEqual(self.counts(), 43)
        with self.assertRaises(store.OfflineError):
            weekly.bind(self.root, SLOT, [PAIR_A, PAIR_B], run_id='123')
        with self.assertRaises(store.OfflineError):
            weekly.bind(self.root, '20261130-0900', [('agent_memory', 'agent_memory-20261130-0900')], run_id='123')

    def test_only_matched_local_weekly_proof_excuses_monthly_charge(self):
        event = {'weekly_budget_slot': SLOT, 'reservation_id': 'fixture'}
        args = (*PAIR_A, 'research', event)
        self.assertFalse(weekly.exempt_from_monthly(
            self.root, *args, {}, identity_field='reservation_id'))
        weekly.bind(self.root, SLOT, [PAIR_A])
        self.assertFalse(weekly.exempt_from_monthly(
            self.root, *args, {}, identity_field='reservation_id'))
        with batch.global_budget_lock(self.root):
            weekly.reserve(self.root, *PAIR_A, 'research', 'fixture')
        self.assertTrue(weekly.exempt_from_monthly(
            self.root, *args, {}, identity_field='reservation_id'))
        event['weekly_budget_slot'] = 'not-a-slot'
        with self.assertRaises(store.OfflineError):
            weekly.exempt_from_monthly(self.root, *args, {}, identity_field='reservation_id')

    def test_missing_hash_or_corrupt_ledger_is_a_failure_not_a_cutoff(self):
        weekly.bind(self.root, SLOT, [PAIR_A])
        with batch.global_budget_lock(self.root):
            weekly.reserve(self.root, *PAIR_A, 'research', 'entry')
            path = self.root / weekly.DIRECTORY / SLOT / 'events' / '000001.yaml.sha256'
            path.unlink()
            with self.assertRaises(store.OfflineError) as failure:
                weekly.reserve(self.root, *PAIR_A, 'research', 'next')
        self.assertNotIsInstance(failure.exception, weekly.Cutoff)
