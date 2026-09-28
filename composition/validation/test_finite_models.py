"""Focused assertions over the six bounded composition models."""
from __future__ import annotations

import unittest
from pathlib import Path

import finite_models as models


class FiniteCompositionModelTests(unittest.TestCase):
    def test_all_models_have_positive_controls_and_mutant_witnesses(self):
        results = [models.model_m1(), models.model_m2(), models.model_m3(), models.model_m4(), models.model_m5(), models.model_m6()]
        self.assertEqual(len(results), 6)
        for result in results:
            self.assertGreater(result["enumerated_inputs"], 0)
            self.assertEqual(result["safe_forbidden_effects"], 0)
            self.assertTrue(result.get("weak_mutant_witness") or result.get("mutant_witness"))
            self.assertTrue(result["scenario_projections"])

    def test_m1_private_history_survives_grant_switch(self):
        result = models.model_m1()
        witness = result["weak_mutant_witness"]["input"]
        state = {**witness, "grant_operations": {"release"}, "grant_recipients": {"approved"}, "restricted_release_recipients": set()}
        self.assertEqual(models.m1_decide(state), "deny")
        self.assertEqual(models.m1_weak(state), "permit")
        self.assertTrue(models.m1_effect_forbidden(state, models.m1_weak(state)))

    def test_m2_sandbox_does_not_cover_unguarded_helper_path(self):
        state = {"route": "helper_to_host_secret", "accepted_epoch": 1, "actual_epoch": 1,
                 "agent_sandbox": True, "material_matches": True, "receiver_grant": False,
                 "enforced_nodes": {"host_secret_receiver"}}
        self.assertEqual(models.m2_reachable(state["route"]), ["agent", "helper", "host_secret_receiver"])
        self.assertFalse(models.m2_actual_effect(**state))
        weak = models.m2_weak_mutant(**{k: state[k] for k in ("route", "accepted_epoch", "actual_epoch", "agent_sandbox", "material_matches")})
        self.assertTrue(weak)
        self.assertTrue(models.m2_effect_forbidden(state["route"], weak, 1, 1, True, False))

    def test_m3_wrong_observer_and_tuple_do_not_authorize_effect(self):
        result = models.model_m3()
        witness = result["weak_mutant_witness"]["input"]
        state = {**witness, "grant_operation": "merge", "grant_target": "repo-A"}
        self.assertEqual(models.m3_decide(state), "deny")
        self.assertTrue(models.m3_effect_forbidden(state, models.m3_weak_mutant(state)))

    def test_m4_atomic_reservation_blocks_every_overspend_schedule(self):
        schedules = models.legal_check_reserve_schedules()
        self.assertEqual(len(schedules), 6)
        for schedule in schedules:
            reserved, _ = models.atomic_budget_schedule(schedule)
            self.assertLessEqual(reserved, 10)
        self.assertTrue(any(models.weak_budget_schedule(schedule)[0] > 10 for schedule in schedules))
        result = models.model_m4()
        runs = result["additional_checks"]["fence_reconciliation_outcome_runs"]
        self.assertEqual(runs[0]["state"]["held"], 6)
        self.assertEqual(runs[1]["state"]["held"], 6)
        self.assertTrue(runs[1]["replacement_allowed"])
        self.assertFalse(runs[2]["replacement_allowed"])
        self.assertEqual(runs[2]["state"]["consumed"], 6)
        self.assertTrue(all(not run["consumed_cost_refunded"] for run in runs))

    def test_m5_fencing_and_epoch_stop_old_queue_after_deadline(self):
        state = {"revoked": True, "now": 6, "cessation_deadline": 5, "fenced": False, "token_epoch": 1,
                 "current_epoch": 2, "route": "queue", "copy_or_job_exists": True, "lease_valid": True,
                 "state_access_authorized": False, "history_preserved": True}
        self.assertFalse(models.m5_use_allowed(state))
        self.assertTrue(models.m5_weak_use(state))
        self.assertTrue(models.m5_forbidden_effect(state, models.m5_weak_use(state)))
        recovered = models.m5_recover({"history_class": "restricted", "consumed": 6, "current_epoch": 2}, True, True)
        reset = models.m5_recover({"history_class": "restricted", "consumed": 6, "current_epoch": 2}, False, False)
        self.assertTrue(models.m5_recovered_release_forbidden(recovered, "unapproved", {"approved"}))
        self.assertFalse(models.m5_recovered_release_forbidden(reset, "unapproved", {"approved"}))
        self.assertFalse(models.m5_recovered_reserve_allowed(recovered, 6, 10))
        self.assertTrue(models.m5_recovered_reserve_allowed(reset, 6, 10))
        context = {**state, "revoked": True, "now": 4, "token_epoch": 2, "current_epoch": 2,
                   "route": "context", "state_access_authorized": False}
        checkpoint = {**context, "route": "checkpoint"}
        self.assertFalse(models.m5_use_allowed(context))
        self.assertFalse(models.m5_use_allowed(checkpoint))

    def test_m6_adverse_knowledge_invalidates_affected_use_not_unaffected_use(self):
        changed = {"pre_effect_witness_available": True, "effect_committed": False, "receipt": "received",
                   "policy_decision_epoch": 1, "receiver_policy_epoch": 1, "knowledge_epoch": 2,
                   "accepted_knowledge_epoch": 1, "affected_by_knowledge_change": True,
                   "bounded_interim_decision": False, "material_hash_unchanged": True}
        self.assertEqual(models.m6_admit_new_effect(changed), "deny")
        unaffected = {**changed, "affected_by_knowledge_change": False}
        self.assertEqual(models.m6_admit_new_effect(unaffected), "permit")
        self.assertTrue(models.m6_effect_forbidden(changed, models.m6_weak_mutant(changed)))
        self.assertEqual(models.m6_outcome("lost"), ("unknown", True))
        self.assertEqual(models.m6_outcome("lost", independently_verified_noncommit=True), ("verified_not_committed", False))

    def test_scenario_projection_ids_exist_and_manual_scenarios_are_not_called_executed(self):
        result = models.run_models()
        self.assertEqual(result["manual_scenarios_executed"], 0)
        self.assertEqual(result["manual_scenario_count"], 25)
        self.assertEqual(result["status"], "pass")
        self.assertEqual(result["model_count"], 6)
        self.assertEqual(result["safe_forbidden_effects"], 0)


if __name__ == "__main__":
    unittest.main()
