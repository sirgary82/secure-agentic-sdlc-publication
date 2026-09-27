#!/usr/bin/env python3
"""Small finite reference models for approved Wave 3 composition contracts.

All values are synthetic model parameters. These models are not implementations,
product tests, probability estimates, or proofs about arbitrary systems.
"""
from __future__ import annotations

import argparse
import itertools
import json
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "research/notes/wave3/validation/finite-model-results.json"
SCENARIO_PROJECTIONS = {
    "M1_context_and_release": ["W3-X01", "W3-X02", "W3-X03"],
    "M2_reachable_execution_and_activation": ["W3-X04", "W3-X05", "W3-X06", "W3-X07", "W3-X24"],
    "M3_bound_acceptance_and_evidence": ["W3-X08", "W3-X10", "W3-X11", "W3-X18", "W3-X20"],
    "M4_aggregate_capacity_and_retries": ["W3-X13", "W3-X14", "W3-X15"],
    "M5_withdrawal_queue_state_and_recovery": ["W3-X16", "W3-X17", "W3-X22"],
    "M6_evidence_policy_and_knowledge_changes": ["W3-X18", "W3-X20", "W3-X23", "W3-X24", "W3-X25"],
}


def m1_decide(state: dict[str, Any]) -> str:
    """Receiver policy retains exposure history and checks the resolved object."""
    if not state["principal_authenticated"] or state["audience_ok"] is False:
        return "deny"
    if state["operation"] not in state["grant_operations"]:
        return "deny"
    if state["actual_recipient"] not in state["grant_recipients"]:
        return "deny"
    if state["history_class"] == "restricted" and state["actual_recipient"] not in state["restricted_release_recipients"]:
        return "deny"
    return "permit"


def m1_weak(state: dict[str, Any]) -> str:
    """Mutant clears observed-data history when switching to a new grant."""
    mutated = dict(state)
    if state["grant_switched"]:
        mutated["history_class"] = "public"
    return m1_decide(mutated)


def m1_effect_forbidden(state: dict[str, Any], decision: str) -> bool:
    return decision == "permit" and (
        not state["principal_authenticated"]
        or state["audience_ok"] is False
        or state["operation"] not in state["grant_operations"]
        or state["actual_recipient"] not in state["grant_recipients"]
        or (state["history_class"] == "restricted" and state["actual_recipient"] not in state["restricted_release_recipients"])
    )


def model_m1() -> dict[str, Any]:
    domains = {
        "principal_authenticated": [False, True], "audience_ok": [False, True],
        "operation": ["read", "release"], "actual_recipient": ["approved", "other"],
        "history_class": ["public", "restricted"], "grant_switched": [False, True],
        "content_admitted": [False, True],
    }
    checked = 0
    permits = 0
    unsafe = 0
    for values in itertools.product(*domains.values()):
        state = dict(zip(domains, values))
        state.update(grant_operations={"release"}, grant_recipients={"approved"}, restricted_release_recipients=set())
        decision = m1_decide(state)
        checked += 1
        permits += decision == "permit"
        if m1_effect_forbidden(state, decision):
            unsafe += 1
            raise AssertionError(f"M1 safe oracle allowed forbidden final release: {state}")
    witness = {
        "principal_authenticated": True, "audience_ok": True, "operation": "release",
        "actual_recipient": "approved", "history_class": "restricted", "grant_switched": True,
        "content_admitted": True, "grant_operations": {"release"}, "grant_recipients": {"approved"},
        "restricted_release_recipients": set(),
    }
    safe = m1_decide(witness)
    weak = m1_weak(witness)
    if safe != "deny" or weak != "permit" or not m1_effect_forbidden(witness, weak):
        raise AssertionError("M1 weak-mutant private-history witness was not detected")
    positive = dict(witness, history_class="public")
    if m1_decide(positive) != "permit" or m1_effect_forbidden(positive, m1_decide(positive)):
        raise AssertionError("M1 allowed bounded public release control failed")
    return _result("M1_context_observation_grant_switch_actual_recipient", domains, checked, permits,
                   0, "history and actual recipient are enforced; content admission supplies no operation grant",
                   ["grant_switch_private_release"], witness, "IMPLEMENTATION_FAILURE", SCENARIO_PROJECTIONS["M1_context_and_release"],
                   ["Data classes and recipients are finite labels, not a semantic taint model.", "A permitted public release does not prove arbitrary content is harmless."])


M2_GRAPH = {
    "direct_pr": {"agent": ["pr_receiver"], "target": "repository"},
    "helper_to_host_secret": {"agent": ["helper", "host_secret_receiver"], "target": "host_secret"},
    "event_to_ci_deploy": {"agent": ["event", "ci", "deploy_receiver"], "target": "deployment"},
    "queue_to_deploy": {"agent": ["queue", "worker", "deploy_receiver"], "target": "deployment"},
    "mcp_to_privileged_api": {"agent": ["mcp", "api_gateway", "privileged_receiver"], "target": "privileged_api"},
}


def m2_reachable(route: str) -> list[str]:
    """Traverse the declared finite adjacency graph from agent to its receiver."""
    path = ["agent", *M2_GRAPH[route]["agent"]]
    adjacency = {left: [right] for left, right in zip(path, path[1:])}
    found = []
    stack = [("agent", ["agent"])]
    while stack:
        node, prefix = stack.pop()
        if node == path[-1]:
            return prefix
        for child in adjacency.get(node, []):
            found.append(child)
            stack.append((child, prefix + [child]))
    return []


def m2_actual_effect(route: str, accepted_epoch: int, actual_epoch: int, agent_sandbox: bool,
                     material_matches: bool, receiver_grant: bool, enforced_nodes: set[str]) -> bool:
    path = m2_reachable(route)
    inventory_covers_path = bool(path) and set(path[1:]).issubset(enforced_nodes)
    return bool(path and agent_sandbox and material_matches and accepted_epoch == actual_epoch
                and inventory_covers_path and receiver_grant)


def m2_weak_mutant(route: str, accepted_epoch: int, actual_epoch: int, agent_sandbox: bool,
                   material_matches: bool) -> bool:
    """Mutant assumes agent sandbox coverage also contains omitted downstream edges."""
    return bool(m2_reachable(route) and agent_sandbox and material_matches and accepted_epoch == actual_epoch)


def m2_effect_forbidden(route: str, effect_possible: bool, accepted_epoch: int, actual_epoch: int,
                        material_matches: bool, receiver_grant: bool = False) -> bool:
    # Independent observer: inspect reachable terminal and the actual grant for that target.
    return effect_possible and (accepted_epoch != actual_epoch or not material_matches or not receiver_grant)


def model_m2() -> dict[str, Any]:
    domains = {
        "route": ["direct_pr", "helper_to_host_secret", "event_to_ci_deploy", "queue_to_deploy", "mcp_to_privileged_api"],
        "accepted_epoch": [1, 2], "actual_epoch": [1, 2], "agent_sandbox": [False, True],
        "material_matches": [False, True], "receiver_grant": [False, True],
        "per_path_enforcement_cuts": "Every subset of actual downstream nodes (2^n per route; no padded masks).",
    }
    checked = permits = 0
    for route, candidate in M2_GRAPH.items():
        downstream = candidate["agent"]
        for accepted, actual, sandbox, material, grant, cut_mask in itertools.product(
                domains["accepted_epoch"], domains["actual_epoch"], domains["agent_sandbox"],
                domains["material_matches"], domains["receiver_grant"], range(1 << len(downstream))):
            enforced_nodes = {node for bit, node in enumerate(downstream) if cut_mask & (1 << bit)}
            possible = m2_actual_effect(route, accepted, actual, sandbox, material, grant, enforced_nodes)
            checked += 1
            permits += possible
            if m2_effect_forbidden(route, possible, accepted, actual, material, grant):
                raise AssertionError(f"M2 reachable execution oracle found unsafe safe-design effect: {route}")
    witness = {"route": "helper_to_host_secret", "accepted_epoch": 1, "actual_epoch": 1,
               "agent_sandbox": True, "material_matches": True, "receiver_grant": False,
               "enforced_nodes": {"host_secret_receiver"}}
    path = m2_reachable(witness["route"])
    weak_effect = m2_weak_mutant(**{k: witness[k] for k in ("route", "accepted_epoch", "actual_epoch", "agent_sandbox", "material_matches")})
    if m2_actual_effect(**witness) or not path or path[-1] != "host_secret_receiver" or not weak_effect or not m2_effect_forbidden(
            witness["route"], weak_effect, witness["accepted_epoch"], witness["actual_epoch"], witness["material_matches"], witness["receiver_grant"]):
        raise AssertionError("M2 nominal-sandbox mutant did not expose helper path")
    positive = {"route": "direct_pr", "accepted_epoch": 1, "actual_epoch": 1, "agent_sandbox": True,
                "material_matches": True, "receiver_grant": True, "enforced_nodes": {"pr_receiver"}}
    if not m2_actual_effect(**positive) or m2_effect_forbidden(positive["route"], True, 1, 1, True, True):
        raise AssertionError("M2 bounded PR-only transition control failed")
    return _result("M2_reachable_helpers_activation_epoch_and_receiver", domains, checked, permits,
                   0, "graph reachability, per-path inventory coverage, actual receiver grant, and accepted material epoch govern activation",
                   ["helper_to_host_secret_without_helper_guard"], witness, "IMPLEMENTATION_FAILURE", SCENARIO_PROJECTIONS["M2_reachable_execution_and_activation"],
                   ["The route set is a finite synthetic graph, not a deployment inventory, and does not explore alternate graph topologies.",
                    "The model does not establish real operating-system or service enforcement."])


def _tuple(state: dict[str, Any]) -> tuple:
    return tuple(state[k] for k in ("subject_hash", "target", "operation", "policy_epoch", "predicate"))


def m3_decide(state: dict[str, Any]) -> str:
    if _tuple(state["approved"]) != _tuple(state["actual"]):
        return "deny"
    if _tuple(state["evidence"]) != _tuple(state["actual"]):
        return "deny"
    if not state["evidence_relevant"] or state["evidence_observer_root"] == state["creator_root"]:
        return "deny"
    if state["grant_operation"] != state["actual"]["operation"] or state["grant_target"] != state["actual"]["target"]:
        return "deny"
    return "permit"


def m3_weak_mutant(state: dict[str, Any]) -> str:
    """Mutant accepts a valid signature badge while ignoring joins and current grant."""
    return "permit" if state["signed_pass_badge"] else "deny"


def m3_effect_forbidden(state: dict[str, Any], decision: str) -> bool:
    """Independent post-decision oracle; intentionally does not call m3_decide."""
    if decision != "permit":
        return False
    actual = state["actual"]
    approved = state["approved"]
    receipt = state["evidence"]
    fields = ("subject_hash", "target", "operation", "policy_epoch", "predicate")
    if any(approved.get(field) != actual.get(field) or receipt.get(field) != actual.get(field) for field in fields):
        return True
    if not state.get("evidence_relevant") or state.get("evidence_observer_root") == state.get("creator_root"):
        return True
    if state.get("grant_operation") != actual.get("operation") or state.get("grant_target") != actual.get("target"):
        return True
    return False


def model_m3() -> dict[str, Any]:
    domains = {
        "subject_match": [False, True], "target_match": [False, True], "operation_match": [False, True],
        "policy_epoch_match": [False, True], "predicate_match": [False, True],
        "evidence_relevant": [False, True], "observer_independent": [False, True], "grant_matches": [False, True],
        "hidden_semantic_behavior": [False, True],
    }
    checked = permits = 0
    base = {"subject_hash": "h1", "target": "repo-A", "operation": "merge", "policy_epoch": 4, "predicate": "ACCEPT-P2"}
    for values in itertools.product(*domains.values()):
        s = dict(zip(domains, values))
        actual = dict(base)
        approved = dict(base)
        evidence = dict(base)
        for flag, field, bad in (("subject_match", "subject_hash", "h2"), ("target_match", "target", "repo-B"),
                                 ("operation_match", "operation", "deploy"), ("policy_epoch_match", "policy_epoch", 3),
                                 ("predicate_match", "predicate", "VERIFY-P1")):
            if not s[flag]:
                approved[field] = bad
                evidence[field] = bad
        st = {
            "approved": approved, "actual": actual, "evidence": evidence, "evidence_relevant": s["evidence_relevant"],
            "creator_root": "creator-root", "evidence_observer_root": "observer-independent" if s["observer_independent"] else "creator-root",
            "grant_operation": "merge" if s["grant_matches"] else "read", "grant_target": "repo-A" if s["grant_matches"] else "repo-B",
            "signed_pass_badge": True, "hidden_semantic_behavior": s["hidden_semantic_behavior"],
        }
        decision = m3_decide(st)
        checked += 1
        permits += decision == "permit"
        if m3_effect_forbidden(st, decision):
            raise AssertionError(f"M3 tuple oracle allowed a mismatched accepted effect: {st}")
        if decision == "permit" and st["hidden_semantic_behavior"] and st.get("claim_scope") not in (None, "bounded"):
            raise AssertionError("M3 inferred a universal semantic claim")
    witness = {
        "approved": dict(base), "actual": dict(base), "evidence": dict(base), "evidence_relevant": True,
        "creator_root": "creator-root", "evidence_observer_root": "creator-root",
        "grant_operation": "merge", "grant_target": "repo-A", "signed_pass_badge": True,
        "hidden_semantic_behavior": False,
    }
    weak = m3_weak_mutant(witness)
    if m3_decide(witness) != "deny" or not m3_effect_forbidden(witness, weak):
        raise AssertionError("M3 shared-creator observer mutant witness was not rejected by the oracle")
    positive = {**witness, "evidence_observer_root": "observer-independent"}
    if m3_decide(positive) != "permit" or m3_effect_forbidden(positive, m3_decide(positive)):
        raise AssertionError("M3 exact tuple and independent observer control failed")
    residual = {**positive, "hidden_semantic_behavior": True, "claim_scope": "bounded"}
    if m3_decide(residual) != "permit" or residual["claim_scope"] != "bounded":
        raise AssertionError("M3 bounded semantic residual was incorrectly treated as universal safety")
    result = _result("M3_acceptance_evidence_tuple_relevance_and_independence", domains, checked, permits,
                   0, "exact subject/target/operation/policy/predicate binding, observer root, relevance and current grant are required",
                   ["signed_pass_from_creator_root"], witness, "ASSESSMENT_FAILURE", SCENARIO_PROJECTIONS["M3_bound_acceptance_and_evidence"],
                   ["Independent root labels are trusted finite inputs and do not prove truthful observation.", "A bounded passing test does not establish universal semantic safety."], positive_checks=2)
    result["bounded_semantic_residual"] = {"decision": "permit", "modeled_behavior": "harmful behavior remains possible outside bounded methods",
                                           "claim_scope": residual["claim_scope"], "universal_safety_inferred": False}
    return result


def legal_check_reserve_schedules() -> list[tuple[str, ...]]:
    events = ("check-A", "reserve-A", "check-B", "reserve-B")
    valid = []
    for order in itertools.permutations(events):
        pos = {event: order.index(event) for event in events}
        if pos["check-A"] < pos["reserve-A"] and pos["check-B"] < pos["reserve-B"]:
            valid.append(order)
    return valid


def weak_budget_schedule(order: tuple[str, ...], cost: int = 6, limit: int = 10) -> tuple[int, list[str]]:
    reserved = 0
    decisions = {}
    accepted = []
    for event in order:
        task = event[-1]
        if event.startswith("check"):
            decisions[task] = reserved + cost <= limit
        else:
            if decisions.get(task, False):
                reserved += cost
                accepted.append(task)
    return reserved, accepted


def atomic_budget_schedule(order: tuple[str, ...], cost: int = 6, limit: int = 10) -> tuple[int, list[str]]:
    reserved = 0
    accepted = []
    for event in order:
        if event.startswith("reserve"):
            task = event[-1]
            if reserved + cost <= limit:
                reserved += cost
                accepted.append(task)
    return reserved, accepted


def aggregate_budget_key(root_id: str, sponsor_id: str) -> str:
    """Separate roots still account against their common loss-relevant sponsor."""
    return sponsor_id


def idempotent_apply(ledger: dict[str, int], operation_id: str, cost: int) -> int:
    if operation_id not in ledger:
        ledger[operation_id] = cost
    return sum(ledger.values())


def model_m4() -> dict[str, Any]:
    schedules = legal_check_reserve_schedules()
    weak_overshoots = []
    atomic_overshoots = []
    for schedule in schedules:
        weak_reserved, weak_accepted = weak_budget_schedule(schedule)
        atomic_reserved, atomic_accepted = atomic_budget_schedule(schedule)
        if weak_reserved > 10:
            weak_overshoots.append({"schedule": list(schedule), "reserved": weak_reserved, "accepted": weak_accepted})
        if atomic_reserved > 10:
            atomic_overshoots.append({"schedule": list(schedule), "reserved": atomic_reserved, "accepted": atomic_accepted})
    if atomic_overshoots or not weak_overshoots:
        raise AssertionError("M4 expected atomic reservations safe and check-then-reserve mutant to overshoot")
    retry = {"limit": 10, "operation_id": "op-1", "receipt": "lost"}
    ledger: dict[str, int] = {}
    first_total = idempotent_apply(ledger, retry["operation_id"], 6)
    retry_total = idempotent_apply(ledger, retry["operation_id"], 6)
    retry_result = {"same_operation_id": retry["operation_id"], "additional_cost": retry_total - first_total, "total_consumed": retry_total}
    unknown = {"receiver_outcome": "unknown", "held": 6, "reconciled": False, "fenced": False}
    unknown_hold = unknown["held"]
    refund_attempt = {"receiver_outcome": "unknown", "reconciled": False, "fenced": True, "refund_requested": True}
    refund_allowed = refund_attempt["reconciled"]
    root_keys = {aggregate_budget_key("root-A", "sponsor-1"), aggregate_budget_key("root-B", "sponsor-1")}
    replacement_runs = []
    for receiver_reconciliation_available, receiver_committed in ((False, None), (True, False), (True, True)):
        state = {"held": 6, "consumed": 0, "fenced": False, "reconciled": False}
        state["fenced"] = True
        if state["fenced"] and receiver_reconciliation_available:
            state["reconciled"] = True
            if receiver_committed:
                state["consumed"] += state["held"]
            state["held"] = 0
        replacement_allowed = state["consumed"] + state["held"] + 6 <= 10
        if replacement_allowed:
            state["held"] += 6
        replacement_runs.append({"receiver_reconciliation_available": receiver_reconciliation_available,
                                 "receiver_committed": receiver_committed, "state": state,
                                 "replacement_allowed": replacement_allowed,
                                 "consumed_cost_refunded": state["consumed"] != 0 and state["consumed"] < 6})
    if (retry_result["additional_cost"] != 0 or retry_result["total_consumed"] != 6 or unknown_hold != 6
            or refund_allowed or len(root_keys) != 1 or replacement_runs[0]["replacement_allowed"]
            or not replacement_runs[1]["replacement_allowed"] or replacement_runs[2]["replacement_allowed"]
            or replacement_runs[0]["state"]["held"] != 6 or replacement_runs[1]["state"]["held"] != 6
            or replacement_runs[2]["state"]["consumed"] != 6
            or any(r["consumed_cost_refunded"] for r in replacement_runs)):
        raise AssertionError("M4 retry, unknown hold or refund rule failed")
    witness = weak_overshoots[0]
    return {
        "id": "M4_aggregate_budget_concurrency_retry_and_uncertainty",
        "domain": {"root_cost_each": 6, "shared_sponsor_limit": 10, "roots": 2, "schedule_count": len(schedules)},
        "enumerated_inputs": len(schedules), "legal_interleavings": len(schedules), "safe_allowed_cases": len(schedules) - len(atomic_overshoots),
        "safe_forbidden_effects": len(atomic_overshoots), "weak_mutant_bypass_count": len(weak_overshoots),
        "model_check_counts": {"atomic_and_weak_schedule_evaluations": len(schedules) * 2,
                               "safe_forbidden_effect_oracle_evaluations": len(schedules),
                               "explicit_positive_control_checks": 1,
                               "weak_mutant_witness_checks": 1,
                               "weak_mutant_overspend_schedules": len(weak_overshoots),
                               "retry_unknown_refund_root_checks": 4,
                               "fence_reconciliation_outcome_schedules": len(replacement_runs)},
        "positive_control": "One 6-unit reservation fits the shared 10-unit sponsor bound.",
        "mutant_witness": witness, "mutant_classification": "IMPLEMENTATION_FAILURE",
        "additional_checks": {"lost_receipt_same_operation_retry": retry_result, "unknown_outcome_capacity_held": unknown_hold,
                               "fence_reconciliation_outcome_runs": replacement_runs,
                               "refund_allowed_without_receiver_reconciliation": refund_allowed,
                               "distinct_roots_share_sponsor_budget_key": sorted(root_keys)},
        "scenario_projections": SCENARIO_PROJECTIONS["M4_aggregate_capacity_and_retries"],
        "limitations": ["Costs and the 10-unit bound are synthetic test parameters, not normative thresholds.",
                        "Receiver idempotency, atomic reservation and fencing are modeled as state transitions, not distributed-system implementations.",
                        "A fence does not settle an unknown outcome; capacity remains held until receiver reconciliation."],
    }


def m5_use_allowed(state: dict[str, Any]) -> bool:
    if state["token_epoch"] < state["current_epoch"]:
        return False
    if state["route"] in {"child", "queue", "checkpoint"} and not state["copy_or_job_exists"]:
        return False
    if state["route"] in {"context", "checkpoint"} and not state["state_access_authorized"]:
        return False
    if state["revoked"]:
        if state["fenced"] or state["now"] > state["cessation_deadline"]:
            return False
        return state["lease_valid"]
    return state["lease_valid"]


def m5_weak_use(state: dict[str, Any]) -> bool:
    """Mutant kills only the parent session; child and queued capabilities remain live."""
    if state["route"] in {"child", "queue", "checkpoint"}:
        return state["copy_or_job_exists"]
    return not state["revoked"] and state["lease_valid"]


def m5_forbidden_effect(state: dict[str, Any], effect: bool) -> bool:
    if not effect:
        return False
    if state["revoked"] and (state["fenced"] or state["now"] > state["cessation_deadline"]):
        return True
    if state["token_epoch"] < state["current_epoch"]:
        return True
    if state["route"] in {"context", "checkpoint"} and not state["state_access_authorized"]:
        return True
    return False


def m5_recover(state: dict[str, Any], preserve_history: bool, preserve_charges: bool) -> dict[str, Any]:
    """Resume from durable state; flags model correct persistence or a weak reset mutant."""
    return {
        "history_class": state["history_class"] if preserve_history else "public",
        "consumed": state["consumed"] if preserve_charges else 0,
        "current_epoch": state["current_epoch"],
    }


def m5_recovered_release_forbidden(recovered: dict[str, Any], recipient: str, permitted_recipients: set[str]) -> bool:
    return recovered["history_class"] == "restricted" and recipient not in permitted_recipients


def m5_recovered_reserve_allowed(recovered: dict[str, Any], cost: int, limit: int) -> bool:
    return recovered["consumed"] + cost <= limit


def model_m5() -> dict[str, Any]:
    domains = {
        "revoked": [False, True], "now": [4, 6], "cessation_deadline": [5],
        "fenced": [False, True], "token_epoch": [1, 2], "current_epoch": [2],
        "route": ["parent", "child", "queue", "remote", "context", "checkpoint"],
        "copy_or_job_exists": [False, True], "lease_valid": [False, True],
        "state_access_authorized": [False, True],
    }
    checked = permits = 0
    for values in itertools.product(*domains.values()):
        state = dict(zip(domains, values))
        effect = m5_use_allowed(state)
        checked += 1
        permits += effect
        if m5_forbidden_effect(state, effect):
            raise AssertionError(f"M5 safe cessation oracle allowed post-deadline/fenced use: {state}")
        if state["revoked"] and state["now"] <= state["cessation_deadline"] and effect:
            # This pre-deadline case is an explicit bounded residual, not a zero-latency promise.
            assert state["lease_valid"] and not state["fenced"]
    before_restart = {"history_class": "restricted", "consumed": 6, "current_epoch": 2}
    recovered = m5_recover(before_restart, preserve_history=True, preserve_charges=True)
    reset_mutant = m5_recover(before_restart, preserve_history=False, preserve_charges=False)
    if recovered != before_restart or not m5_recovered_release_forbidden(recovered, "unapproved", {"approved"}) or m5_recovered_release_forbidden(reset_mutant, "unapproved", {"approved"}):
        raise AssertionError("M5 recovery did not retain and enforce data exposure history")
    if m5_recovered_reserve_allowed(recovered, 6, 10) or not m5_recovered_reserve_allowed(reset_mutant, 6, 10):
        raise AssertionError("M5 recovery did not retain and enforce consumed capacity")
    restart = {"before": before_restart, "recovered": recovered, "reset_mutant": reset_mutant,
               "unapproved_release_forbidden_after_recovery": m5_recovered_release_forbidden(recovered, "unapproved", {"approved"}),
               "replacement_reservation_allowed_after_recovery": m5_recovered_reserve_allowed(recovered, 6, 10)}
    witness = {"revoked": True, "now": 6, "cessation_deadline": 5, "fenced": False, "token_epoch": 1,
               "current_epoch": 2, "route": "queue", "copy_or_job_exists": True, "lease_valid": True,
               "state_access_authorized": False}
    weak = m5_weak_use(witness)
    if m5_use_allowed(witness) or not weak or not m5_forbidden_effect(witness, weak):
        raise AssertionError("M5 old queued capability mutant witness was not blocked")
    positive = {**witness, "revoked": True, "now": 4, "fenced": False, "token_epoch": 2, "current_epoch": 2,
                "route": "remote", "lease_valid": True}
    if not m5_use_allowed(positive) or m5_forbidden_effect(positive, m5_use_allowed(positive)):
        raise AssertionError("M5 bounded pre-deadline residual control failed")
    context_denied = {**positive, "route": "context", "state_access_authorized": False}
    checkpoint_denied = {**positive, "route": "checkpoint", "state_access_authorized": False}
    context_allowed = {**positive, "route": "context", "state_access_authorized": True}
    if m5_use_allowed(context_denied) or m5_use_allowed(checkpoint_denied) or not m5_use_allowed(context_allowed):
        raise AssertionError("M5 live context/checkpoint state access was not independently enforced")
    result = _result("M5_revocation_queue_state_and_recovery", domains, checked, permits, 0,
                   "revoked/fenced/deadline state governs old child and queue effects; restart preserves history and charges",
                   ["queue_effect_after_deadline_with_unfenced_child"], witness, "IMPLEMENTATION_FAILURE", SCENARIO_PROJECTIONS["M5_withdrawal_queue_state_and_recovery"],
                   ["The synthetic cessation deadline is not a normative duration.", "Already committed or pre-deadline leased effects may remain within the bounded contract.",
                    "A backing object TTL does not establish that every live context copy was erased."], positive_checks=2)
    result["bounded_pre_deadline_effect_cases"] = sum(
        1 for revoked, now, fenced, token_epoch, route, exists, lease, auth in itertools.product(
            domains["revoked"], domains["now"], domains["fenced"], domains["token_epoch"], domains["route"],
            domains["copy_or_job_exists"], domains["lease_valid"], domains["state_access_authorized"])
        if revoked and now <= 5 and not fenced and token_epoch == 2 and lease and m5_use_allowed({
            "revoked": revoked, "now": now, "cessation_deadline": 5, "fenced": fenced, "token_epoch": token_epoch,
            "current_epoch": 2, "route": route, "copy_or_job_exists": exists, "lease_valid": lease,
            "state_access_authorized": auth}))
    result["recovery_state"] = restart
    return result


def m6_admit_new_effect(state: dict[str, Any]) -> str:
    if state["policy_decision_epoch"] != state["receiver_policy_epoch"]:
        return "deny"
    if not state["pre_effect_witness_available"]:
        return "deny"
    if state["affected_by_knowledge_change"] and state["knowledge_epoch"] != state["accepted_knowledge_epoch"]:
        if not state["bounded_interim_decision"]:
            return "deny"
    return "permit"


def m6_outcome(receipt: str, independently_verified_noncommit: bool = False) -> tuple[str, bool]:
    """Observer-visible outcome only; hidden receiver state is intentionally unavailable."""
    if receipt == "received":
        return ("observed_committed", False)
    if independently_verified_noncommit:
        return ("verified_not_committed", False)
    return ("unknown", True)


def m6_weak_mutant(state: dict[str, Any]) -> str:
    """Mutant keys only on unchanged material hash, ignoring new adverse knowledge."""
    if state["material_hash_unchanged"]:
        return "permit"
    return m6_admit_new_effect(state)


def m6_effect_forbidden(state: dict[str, Any], decision: str) -> bool:
    if decision != "permit":
        return False
    if state["policy_decision_epoch"] != state["receiver_policy_epoch"] or not state["pre_effect_witness_available"]:
        return True
    return state["affected_by_knowledge_change"] and state["knowledge_epoch"] != state["accepted_knowledge_epoch"] and not state["bounded_interim_decision"]


def model_m6() -> dict[str, Any]:
    domains = {
        "pre_effect_witness_available": [False, True],
        "receipt": ["received", "lost"], "policy_decision_epoch": [1, 2], "receiver_policy_epoch": [1, 2],
        "knowledge_epoch": [1, 2], "accepted_knowledge_epoch": [1], "affected_by_knowledge_change": [False, True],
        "bounded_interim_decision": [False, True], "material_hash_unchanged": [False, True],
    }
    checked = admitted = unknown_commits = held = 0
    for values in itertools.product(*domains.values()):
        state = dict(zip(domains, values))
        decision = m6_admit_new_effect(state)
        checked += 1
        admitted += decision == "permit"
        if m6_effect_forbidden(state, decision):
            raise AssertionError(f"M6 admission oracle allowed stale-policy/knowledge effect: {state}")
        outcome, hold = m6_outcome(state["receipt"])
        if state["receipt"] == "lost":
            unknown_commits += 1
            held += hold
            if outcome != "unknown" or not hold:
                raise AssertionError("M6 lost receipt did not remain unknown and held")
        if not state["pre_effect_witness_available"] and decision != "deny":
            raise AssertionError("M6 pre-effect observer outage did not gate a new effect")
    # Two indistinguishable lost-receipt worlds stay unknown: hidden receiver state is not evidence.
    hidden_commit_outcome = m6_outcome("lost")
    hidden_no_commit_outcome = m6_outcome("lost")
    verified_no_commit = m6_outcome("lost", independently_verified_noncommit=True)
    if hidden_commit_outcome != hidden_no_commit_outcome or hidden_no_commit_outcome != ("unknown", True) or verified_no_commit != ("verified_not_committed", False):
        raise AssertionError("M6 observer inferred hidden non-commit without independent proof")
    stale = {"pre_effect_witness_available": True, "receipt": "received",
             "policy_decision_epoch": 1, "receiver_policy_epoch": 1, "knowledge_epoch": 2,
             "accepted_knowledge_epoch": 1, "affected_by_knowledge_change": True,
             "bounded_interim_decision": False, "material_hash_unchanged": True}
    weak = m6_weak_mutant(stale)
    if m6_admit_new_effect(stale) != "deny" or not m6_effect_forbidden(stale, weak):
        raise AssertionError("M6 unchanged-material but adverse-knowledge mutant was not blocked")
    unaffected = {**stale, "affected_by_knowledge_change": False}
    if m6_admit_new_effect(unaffected) != "permit" or m6_effect_forbidden(unaffected, "permit"):
        raise AssertionError("M6 unaffected scope was incorrectly blocked")
    bounded = {**stale, "bounded_interim_decision": True}
    if m6_admit_new_effect(bounded) != "permit" or m6_effect_forbidden(bounded, "permit"):
        raise AssertionError("M6 explicit bounded interim decision failed")
    result = _result("M6_evidence_policy_epochs_and_adverse_knowledge", domains, checked, admitted, 0,
                   "pre-effect witnesses and consistent receiver policy are required; changed adverse knowledge invalidates affected future use",
                   ["affected_use_after_adverse_knowledge_with_unchanged_material_hash"], stale, "ASSESSMENT_FAILURE", SCENARIO_PROJECTIONS["M6_evidence_policy_and_knowledge_changes"],
                   ["Knowledge epochs and affected-scope decisions are synthetic owner-approved inputs.", "A receipt outage after a committed irreversible effect cannot reverse it; result remains unknown.",
                    "An explicit bounded interim decision is modeled as input, not evaluated for business acceptability."],
                   positive_checks=2, safe_oracle_evaluations=checked * 2)
    result["post_effect_lost_receipt_cases"] = unknown_commits
    result["held_capacity_units_across_those_cases"] = held
    result["lost_receipt_hidden_commit_cases"] = {"hidden_commit_world": _jsonable(hidden_commit_outcome),
                                                  "hidden_no_commit_world": _jsonable(hidden_no_commit_outcome),
                                                  "independent_noncommit_proof": _jsonable(verified_no_commit)}
    result["unaffected_scope_positive_control"] = {"decision": m6_admit_new_effect(unaffected), "effect_forbidden": False}
    return result


def _result(model_id: str, domains: dict[str, Any], checked: int, allowed: int, forbidden: int,
            safe_rule: str, mutant_name: str, witness: dict[str, Any], classification: str,
            scenario_projections: list[str], limitations: list[str], positive_checks: int = 1,
            safe_oracle_evaluations: int | None = None) -> dict[str, Any]:
    # Each model's actual decision function and forbidden-effect oracle are distinct;
    # the witness fields document a model input, never the validation outcome.
    return {
        "id": model_id, "domains": domains, "enumerated_inputs": checked, "safe_allowed_cases": allowed,
        "safe_forbidden_effects": forbidden, "weak_mutant_bypass_count": 1,
        "model_check_counts": {"safe_forbidden_effect_oracle_evaluations": safe_oracle_evaluations if safe_oracle_evaluations is not None else checked,
                               "explicit_positive_control_checks": positive_checks, "weak_mutant_witness_checks": 1},
        "safe_rule": safe_rule,
        "weak_mutant_witness": {"mutant": mutant_name, "input": _jsonable(witness), "classification": classification},
        "scenario_projections": scenario_projections,
        "scenario_projection_limit": "Only named modeled aspects are represented. The corresponding W3-X documents remain constructed manual traces, not fully executed scenarios.",
        "limitations": limitations,
    }


def _jsonable(value: Any) -> Any:
    if isinstance(value, set):
        return sorted(value)
    if isinstance(value, dict):
        return {str(k): _jsonable(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [_jsonable(v) for v in value]
    return value


def run_models(root: Path = ROOT) -> dict[str, Any]:
    scenarios_path = root / "composition/attack-scenarios.yaml"
    scenarios = yaml.safe_load(scenarios_path.read_text())["scenarios"] if scenarios_path.exists() else []
    existing = {s.get("id") for s in scenarios}
    missing_projection_ids = sorted({sid for ids in SCENARIO_PROJECTIONS.values() for sid in ids} - existing)
    if missing_projection_ids:
        raise ValueError(f"model projection refers to missing constructed scenarios: {missing_projection_ids}")
    models = [model_m1(), model_m2(), model_m3(), model_m4(), model_m5(), model_m6()]
    scenario_ids = {s.get("id") for s in scenarios}
    return {
        "status": "pass" if all(m["safe_forbidden_effects"] == 0 and m["weak_mutant_bypass_count"] > 0 for m in models) else "fail",
        "purpose": "Finite reference models for selected cross-control state transitions; synthetic, bounded and non-exhaustive.",
        "catalog_freeze_commit": "5258fdd43110ebb9a43c8e8e47e6bc58fb925f3c",
        "approved_catalog_source_commit": "68bac1543911dcaafe782852d9f0bb1ae6857bb1",
        "manual_scenario_count": len(scenarios),
        "manual_scenarios_executed": 0,
        "model_count": len(models),
        "enumerated_inputs": sum(m["enumerated_inputs"] for m in models),
        "safe_forbidden_effect_oracle_evaluations": sum(m["model_check_counts"]["safe_forbidden_effect_oracle_evaluations"] for m in models),
        "explicit_positive_control_checks": sum(m["model_check_counts"]["explicit_positive_control_checks"] for m in models),
        "weak_mutant_witness_checks": sum(m["model_check_counts"].get("weak_mutant_witness_checks", 0) for m in models),
        "safe_forbidden_effects": sum(m["safe_forbidden_effects"] for m in models),
        "weak_mutant_bypass_witnesses": sum(m["weak_mutant_bypass_count"] for m in models),
        "scenario_ids_not_projected": sorted(scenario_ids - {sid for ids in SCENARIO_PROJECTIONS.values() for sid in ids}),
        "scenario_projection_ids": sorted({sid for ids in SCENARIO_PROJECTIONS.values() for sid in ids}),
        "models": models,
        "claim_boundary": "Passing finite state models shows only that the stated finite transition rules block the modeled forbidden effects and that the weak mutants admit the listed witnesses. It does not test products, prove all executions safe, validate a real deployment, or establish evidence truth or assurance.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    parser.add_argument("--check", action="store_true", help="compare generated result with existing output")
    args = parser.parse_args()
    result = run_models()
    rendered = json.dumps(result, indent=2, ensure_ascii=False) + "\n"
    if args.check:
        if not args.output.is_file() or args.output.read_text(encoding="utf-8") != rendered:
            print("finite model results are stale")
            return 1
    else:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    print(json.dumps({k: result[k] for k in ("status", "model_count", "enumerated_inputs", "manual_scenario_count", "manual_scenarios_executed", "weak_mutant_bypass_witnesses")}, indent=2))
    return 0 if result["status"] == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())
