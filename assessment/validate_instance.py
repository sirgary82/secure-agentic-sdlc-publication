#!/usr/bin/env python3
"""Structural and conservative semantic checks for Wave 3 assessment instances.

This checks joins, freshness, and impossible promotions. It cannot establish that a
source observation is true, a route inventory is complete, or an owner is authentic.
"""
from __future__ import annotations

import argparse
from datetime import datetime
from pathlib import Path
from typing import Any
import sys

import jsonschema
import yaml

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = ROOT / 'assessment/assessment-schema.yaml'
CATALOG = ROOT / 'controls/controls.yaml'
INDEX = ROOT / 'controls/catalog-index.yaml'
LEVEL = {'L1': 1, 'L2': 2, 'L3': 3}


def _read(path: Path) -> dict:
    return yaml.safe_load(path.read_text())


def _time(value: str) -> datetime:
    return datetime.fromisoformat(value.replace('Z', '+00:00'))


def validate_instance(instance: dict, catalog: dict | None = None,
                      index: dict | None = None) -> list[str]:
    """Return errors; an empty list means only that modeled joins pass these checks."""
    errors: list[str] = []
    schema = _read(SCHEMA)
    shape = jsonschema.Draft202012Validator(schema, format_checker=jsonschema.FormatChecker())
    for issue in sorted(shape.iter_errors(instance), key=lambda e: str(e.path)):
        errors.append(f"schema {'.'.join(map(str, issue.path)) or '<root>'}: {issue.message}")
    if errors:
        return errors
    if catalog is None:
        catalog = _read(CATALOG)
    if index is None:
        index = _read(INDEX)
    controls = {c['id']: c for c in catalog['controls']}
    indexed = {c['id']: c for c in index['controls']}
    predicates = {p['id']: (c['id'], p) for c in controls.values() for p in c['property']['predicates']}
    requirements = {e['id']: c['id'] for c in controls.values() for e in c['evidence']}
    now = _time(instance['invalidation']['last_checked_at'])

    # IDs are unique across the instance. Typed references below distinguish a
    # decision from a grant even if a malicious record borrows another ID.
    groups: dict[str, dict[str, dict]] = {}
    groups['identity'] = {x['id']: x for x in instance['actual_scope']['identities']}
    groups['asset'] = {x['id']: x for x in instance['actual_scope']['assets']}
    groups['provider'] = {x['id']: x for x in instance['actual_scope']['providers']}
    groups['loss'] = {x['id']: x for x in instance['context']['losses']}
    groups['adversary'] = {x['id']: x for x in instance['actual_scope']['declared_adversary']}
    groups['unknown_edge'] = {x['id']: x for x in instance['actual_scope']['unknown_edges']}
    groups['grant'] = {x['id']: x for x in instance['authority_graph']['grants']}
    groups['edge'] = {x['id']: x for x in instance['authority_graph']['edges']}
    for name in ('enforcers', 'observers', 'policies', 'resources', 'operations', 'transitions'):
        groups[name] = {x['id']: x for x in instance['registries'][name]}
    for name in ('execution_paths', 'data_paths', 'network_routes', 'retained_state',
                 'components', 'budgets', 'common_roots', 'owner_decisions', 'tests',
                 'evidence', 'findings', 'exceptions', 'residuals'):
        groups[name] = {x['id']: x for x in instance[name]}
    all_ids: dict[str, str] = {}
    for group, records in groups.items():
        source = (instance['actual_scope']['identities'] if group == 'identity' else
                  instance['actual_scope']['assets'] if group == 'asset' else
                  instance['actual_scope']['providers'] if group == 'provider' else
                  instance['context']['losses'] if group == 'loss' else
                  instance['actual_scope']['declared_adversary'] if group == 'adversary' else
                  instance['actual_scope']['unknown_edges'] if group == 'unknown_edge' else
                  instance['authority_graph']['grants'] if group == 'grant' else
                  instance['authority_graph']['edges'] if group == 'edge' else
                  instance['registries'][group] if group in instance['registries'] else
                  instance[group])
        if len(records) != len(source):
            errors.append(f'{group}: duplicate IDs')
        for rid in records:
            if rid in all_ids:
                errors.append(f'{group}.{rid}: ID already used by {all_ids[rid]}')
            all_ids[rid] = group

    def ref(value: str, group: str | tuple[str, ...], where: str) -> None:
        allowed = (group,) if isinstance(group, str) else group
        if value not in all_ids or all_ids[value] not in allowed:
            errors.append(f'{where}: unresolved {"/".join(allowed)} reference {value}')

    def refs(values: list[str], group: str | tuple[str, ...], where: str) -> None:
        if len(values) != len(set(values)):
            errors.append(f'{where}: duplicate references')
        for value in values:
            ref(value, group, where)

    actor = ('identity', 'resources', 'asset', 'provider', 'components', 'retained_state')
    target = actor + ('enforcers', 'observers', 'policies', 'operations', 'transitions')
    for cap in instance['actual_scope']['capability']:
        ref(cap['subject_ref'], actor, 'actual_scope.capability.subject_ref')
    for asset in instance['actual_scope']['assets']:
        ref(asset['owner_decision_ref'], 'owner_decisions', f"asset.{asset['id']}.owner_decision_ref")
    for provider in instance['actual_scope']['providers']:
        refs(provider['evidence_refs'], 'evidence', f"provider.{provider['id']}.evidence_refs")
    refs(instance['actual_scope']['trusted_roots'], target, 'actual_scope.trusted_roots')
    refs(instance['actual_scope']['compromised_functions'], target, 'actual_scope.compromised_functions')
    ref(instance['context']['workflow_owner_ref'], 'identity', 'context.workflow_owner_ref')
    ref(instance['profile_decisions']['selection_decision_ref'], 'owner_decisions', 'profile_decisions.selection_decision_ref')
    for grant in instance['authority_graph']['grants']:
        p = f"grant.{grant['id']}"
        ref(grant['issuer_ref'], 'identity', p + '.issuer_ref')
        ref(grant['actor_ref'], 'identity', p + '.actor_ref')
        refs(grant['resource_refs'], target, p + '.resource_refs')
        refs(grant['recipient_refs'], target, p + '.recipient_refs')
        refs(grant['parent_refs'], 'grant', p + '.parent_refs')
        refs(grant['budget_refs'], 'budgets', p + '.budget_refs')
    for edge in instance['authority_graph']['edges']:
        p = f"edge.{edge['id']}"
        for field in ('source_ref', 'target_ref', 'actual_subject_ref', 'actual_target_ref'):
            ref(edge[field], target + ('grant',), p + '.' + field)
        refs(edge['evidence_refs'], 'evidence', p + '.evidence_refs')
        if edge['type'] == 'independent_authorization':
            ref(edge['new_grant_ref'], 'grant', p + '.new_grant_ref')
            ref(edge['owner_decision_ref'], 'owner_decisions', p + '.owner_decision_ref')
            for field in ('criterion_evidence_refs', 'subject_target_evidence_refs', 'observer_evidence_refs'):
                refs(edge[field], 'evidence', p + '.' + field)
            for field in ('veto_evidence_ref', 'through_use_evidence_ref', 'alternate_route_evidence_ref'):
                ref(edge[field], 'evidence', p + '.' + field)
            if edge['state'] == 'OBSERVED':
                proof = edge['evidence_refs'] + edge['criterion_evidence_refs'] + edge['subject_target_evidence_refs'] + edge['observer_evidence_refs'] + [edge['veto_evidence_ref'], edge['through_use_evidence_ref'], edge['alternate_route_evidence_ref']]
                if any(not edge[field] for field in ('criterion_evidence_refs', 'subject_target_evidence_refs', 'observer_evidence_refs')):
                    errors.append(p + ': observed independent authorization lacks a required proof class')
                owner = groups['owner_decisions'].get(edge['owner_decision_ref'], {})
                grant = groups['grant'].get(edge['new_grant_ref'], {})
                if not owner.get('accepted') or grant.get('state') != 'OBSERVED':
                    errors.append(p + ': observed independent authorization needs accepted owner decision and observed new grant')
                if grant.get('actor_ref') != edge['actual_subject_ref'] or edge['actual_target_ref'] not in grant.get('resource_refs', []) + grant.get('recipient_refs', []):
                    errors.append(p + ': independent grant does not bind actual subject and target')
                for ev_id in proof:
                    ev = groups['evidence'].get(ev_id, {})
                    if ev.get('source_kind') == 'PROPOSED_ONLY' or (ev and not fresh(ev, now)):
                        errors.append(p + f': {ev_id} cannot establish observed independent authorization')
                if any(groups['evidence'].get(eid, {}).get('subject_ref') != edge['actual_subject_ref'] or groups['evidence'].get(eid, {}).get('target_ref') != edge['actual_target_ref'] for eid in edge['subject_target_evidence_refs']):
                    errors.append(p + ': subject/target proof does not bind actual subject and target')
    for kind in ('enforcers', 'observers', 'policies', 'resources', 'operations', 'transitions'):
        for item in instance['registries'][kind]:
            ref(item['owner_ref'], 'identity', f"registry.{item['id']}.owner_ref")
            refs(item['evidence_refs'], 'evidence', f"registry.{item['id']}.evidence_refs")
            for field, allowed in (('subject_refs', actor), ('target_refs', target), ('operation_refs', 'operations')):
                if field in item: refs(item[field], allowed, f"registry.{item['id']}.{field}")
    for name in ('execution_paths', 'data_paths', 'network_routes'):
        for path in instance[name]:
            p = f"path.{path['id']}"
            ref(path['source_ref'], actor, p + '.source_ref')
            ref(path['target_ref'], actor, p + '.target_ref')
            refs(path['grant_refs'], 'grant', p + '.grant_refs')
            refs(path['enforcer_refs'], 'enforcers', p + '.enforcer_refs')
            refs(path['observer_refs'], 'observers', p + '.observer_refs')
            refs(path['evidence_refs'], 'evidence', p + '.evidence_refs')
    for state in instance['retained_state']:
        p = f"state.{state['id']}"
        ref(state['source_ref'], actor, p + '.source_ref')
        refs(state['consumer_refs'], actor, p + '.consumer_refs')
        ref(state['access_policy_ref'], 'policies', p + '.access_policy_ref')
        refs(state['evidence_refs'], 'evidence', p + '.evidence_refs')
    for component in instance['components']:
        p = f"component.{component['id']}"
        refs(component['dependency_refs'], 'components', p + '.dependency_refs')
        ref(component['source_ref'], actor, p + '.source_ref')
        ref(component['admission_decision_ref'], 'owner_decisions', p + '.admission_decision_ref')
        refs(component['evidence_refs'], 'evidence', p + '.evidence_refs')
    for budget in instance['budgets']:
        p = f"budget.{budget['id']}"
        ref(budget['owner_decision_ref'], 'owner_decisions', p + '.owner_decision_ref')
        refs(budget['unknown_operations'], 'operations', p + '.unknown_operations')
        refs(budget['operation_ids'], 'operations', p + '.operation_ids')
        ref(budget['receiver_fence_ref'], 'enforcers', p + '.receiver_fence_ref')
    for root in instance['common_roots']:
        p = f"common_root.{root['id']}"
        refs(root['affected_enforcer_refs'], 'enforcers', p + '.affected_enforcer_refs')
        refs(root['affected_observer_refs'], 'observers', p + '.affected_observer_refs')
        refs(root['surviving_root_refs'], target, p + '.surviving_root_refs')
        refs(root['evidence_refs'], 'evidence', p + '.evidence_refs')
    for ev in instance['evidence']:
        p = f"evidence.{ev['id']}"
        if ev['requirement_ref'] not in requirements:
            errors.append(p + ': unknown catalog evidence requirement')
        for pred in ev['predicate_refs']:
            if pred not in predicates or predicates[pred][0] != requirements.get(ev['requirement_ref']) or ev['requirement_ref'] not in predicates.get(pred, (None, {'evidence_refs': []}))[1]['evidence_refs']:
                errors.append(p + f': predicate {pred} does not match evidence requirement control')
        if ev['source_kind'] == 'SYNTHETIC_FIXTURE' and not instance['synthetic']:
            errors.append(p + ': synthetic fixture cannot support a non-synthetic instance')
        if ev['source_kind'] == 'OBSERVED_DEPLOYMENT' and instance['synthetic']:
            errors.append(p + ': synthetic instance cannot claim observed deployment evidence')
        ref(ev['producer_ref'], target, p + '.producer_ref')
        ref(ev['observer_ref'], 'observers', p + '.observer_ref')
        refs(ev['consumer_refs'], actor, p + '.consumer_refs')
        ref(ev['subject_ref'], actor, p + '.subject_ref')
        ref(ev['target_ref'], target, p + '.target_ref')
        if 'operation_ref' in ev:
            ref(ev['operation_ref'], 'operations', p + '.operation_ref')
        if _time(ev['collected_at']) > _time(ev['expires_at']):
            errors.append(p + ': collection after expiry')
    for decision in instance['owner_decisions']:
        p = f"owner_decision.{decision['id']}"
        ref(decision['owner_ref'], 'identity', p + '.owner_ref')
        ref(decision['subject_ref'], actor, p + '.subject_ref')
        ref(decision['target_ref'], target, p + '.target_ref')
        refs(decision['authenticity_evidence_refs'], 'evidence', p + '.authenticity_evidence_refs')
        if decision['accepted']:
            if not decision['authenticity_evidence_refs'] or _time(decision['decided_at']) > now or _time(decision['expires_at']) < now:
                errors.append(p + ': accepted decision lacks current owner authenticity or valid decision time')
            for eid in decision['authenticity_evidence_refs']:
                ev = groups['evidence'].get(eid, {})
                if ev and (ev['subject_ref'] != decision['owner_ref'] or ev['source_kind'] == 'PROPOSED_ONLY' or not fresh(ev, now)):
                    errors.append(p + f': {eid} does not authenticate this current owner')
    for test in instance['tests']:
        p = f"test.{test['id']}"
        ref(test['target_ref'], target, p + '.target_ref')
        ref(test['authority_decision_ref'], 'owner_decisions', p + '.authority_decision_ref')
        refs(test['evidence_refs'], 'evidence', p + '.evidence_refs')
    assessed = instance['control_assessments']
    if len(assessed) != len(controls) or {x['control_id'] for x in assessed} != set(controls):
        errors.append('control_assessments: must contain every exact catalog control once')
    if len({x['control_id'] for x in assessed}) != len(assessed):
        errors.append('control_assessments: duplicate control ID')
    results: dict[str, dict] = {}
    for row in assessed:
        cid = row['control_id']; p = f'control.{cid}'
        if cid not in controls or cid not in indexed:
            errors.append(p + ': unknown control'); continue
        expected_preds = {x['id'] for x in controls[cid]['property']['predicates']}
        actual_preds = [x['predicate_id'] for x in row['predicate_results']]
        if set(actual_preds) != expected_preds or len(actual_preds) != len(expected_preds):
            errors.append(p + ': incomplete or duplicate normative predicate set')
        expected_deps = {(x['control'], x['kind'], x['when']) for x in indexed[cid]['dependencies']}
        actual_deps = [(x['control_id'], x['kind'], x['when']) for x in row['dependency_decisions']]
        if set(actual_deps) != expected_deps or len(actual_deps) != len(expected_deps):
            errors.append(p + ': incomplete, duplicate, or changed catalog dependency decisions')
        refs(row.get('absence_evidence_refs', []), 'evidence', p + '.absence_evidence_refs')
        refs(row['enforcement_refs'], 'enforcers', p + '.enforcement_refs')
        if row['applicability'] == 'NOT APPLICABLE':
            if not row.get('absence_evidence_refs'):
                errors.append(p + ': N/A requires actual absence evidence')
            for eid in row.get('absence_evidence_refs', []):
                ev = groups['evidence'].get(eid, {})
                if ev and (ev['source_kind'] == 'PROPOSED_ONLY' or not fresh(ev, now)):
                    errors.append(p + f': N/A evidence {eid} is proposed or stale')
        for dep in row['dependency_decisions']:
            q = p + f".dependency.{dep['control_id']}"
            refs(dep['evidence_refs'], 'evidence', q + '.evidence_refs')
            if dep['decision'] == 'NOT ACTIVATED':
                if not dep['evidence_refs']:
                    errors.append(q + ': nonactivation requires condition/route evidence')
                for eid in dep['evidence_refs']:
                    ev = groups['evidence'].get(eid, {})
                    if ev and (ev['source_kind'] == 'PROPOSED_ONLY' or not fresh(ev, now)):
                        errors.append(q + f': nonactivation evidence {eid} is proposed or stale')
            if dep['decision'] == 'ACTIVATED' and dep['kind'] == 'prerequisite':
                target_row = next((x for x in assessed if x['control_id'] == dep['control_id']), None)
                if target_row and target_row['applicability'] == 'NOT APPLICABLE':
                    errors.append(q + ': activated prerequisite assessed N/A')
        for result in row['predicate_results']:
            pred = result['predicate_id']; q = p + '.' + pred
            if pred in results:
                errors.append(q + ': duplicate predicate result')
            results[pred] = result
            for key, group in [('subject_ref', actor), ('target_ref', target), ('operation_ref', 'operations')]:
                ref(result[key], group, q + '.' + key)
            refs(result['loss_refs'], 'loss', q + '.loss_refs')
            refs(result['adversary_refs'], 'adversary', q + '.adversary_refs')
            refs(result['evidence_refs'], 'evidence', q + '.evidence_refs')
            refs(result['test_refs'], 'tests', q + '.test_refs')
            refs(result['dependent_transition_refs'], 'transitions', q + '.dependent_transition_refs')
            if row['applicability'] == 'APPLICABLE' and result['outcome'] == 'NOT APPLICABLE':
                errors.append(q + ': applicable predicate marked N/A')
            if row['applicability'] == 'UNKNOWN' and result['outcome'] in ('SUPPORTED', 'NOT APPLICABLE'):
                errors.append(q + ': unknown applicability promoted to support or N/A')
            if row['applicability'] == 'NOT APPLICABLE' and result['outcome'] != 'NOT APPLICABLE':
                errors.append(q + ': N/A control has inconsistent predicate outcome')
            if result['outcome'] == 'SUPPORTED':
                if not row['enforcement_refs']:
                    errors.append(q + ': supported predicate lacks declared actual enforcer')
                else:
                    for enf_id in row['enforcement_refs']:
                        enf = groups['enforcers'].get(enf_id, {})
                        if enf and (enf['state'] != 'OBSERVED' or result['subject_ref'] not in enf.get('subject_refs', []) or result['target_ref'] not in enf.get('target_refs', []) or result['operation_ref'] not in enf.get('operation_refs', [])):
                            errors.append(q + f': enforcer {enf_id} does not bind observed subject/target/operation')
                if not row['level_basis'] or cid not in row['level_basis'] or 'remain UNKNOWN' in row['level_basis']:
                    errors.append(q + ': supported predicate lacks specific level basis')
                if result['assessed_level'] == 'L3':
                    ch = [x for x in instance['l3_challenges'] if x['control_id'] == cid]
                    if len(ch) != 1 or ch[0]['outcome'] != 'SUPPORTED' or not ch[0]['surviving_root_refs']:
                        errors.append(q + ': L3 support lacks supported control-specific challenge and survivors')
                required = set(predicates.get(pred, (None, {'evidence_refs': []}))[1]['evidence_refs'])
                covered = set()
                if not result['evidence_refs'] or result['gaps']:
                    errors.append(q + ': supported predicate needs evidence and no recorded gap')
                for eid in result['evidence_refs']:
                    ev = groups['evidence'].get(eid)
                    if not ev: continue
                    if pred not in ev['predicate_refs'] or ev['requirement_ref'] not in required:
                        errors.append(q + f': evidence {eid} does not cover named predicate requirement')
                    else: covered.add(ev['requirement_ref'])
                    if ev['source_kind'] == 'PROPOSED_ONLY' or not fresh(ev, now):
                        errors.append(q + f': evidence {eid} is proposed or stale')
                    if (ev['subject_ref'], ev['target_ref'], ev.get('operation_ref'), ev['version']) != (result['subject_ref'], result['target_ref'], result['operation_ref'], result['version']):
                        errors.append(q + f': evidence {eid} subject/target/operation/version mismatch')
                    if ev['observer_ref'] in instance['actual_scope']['compromised_functions'] or (LEVEL[result['assessed_level']] >= LEVEL[instance['profile_decisions']['target_assurance']] and any(root['compromised_at_target_level'] and ev['observer_ref'] in root['affected_observer_refs'] for root in instance['common_roots'])):
                        errors.append(q + f': evidence {eid} observer shares declared compromised function')
                if required - covered:
                    errors.append(q + f': missing required evidence {sorted(required - covered)}')
                for tid in result['test_refs']:
                    test = groups['tests'].get(tid)
                    if test and (test['result'] != 'PASS' or test['target_ref'] != result['target_ref'] or test['version'] != result['version'] or not set(result['evidence_refs']).issubset(test['evidence_refs'])):
                        errors.append(q + f': test {tid} does not support same target/version/evidence')
            if result['outcome'] == 'PARTIALLY SUPPORTED' and not (result['evidence_refs'] or result['test_refs']):
                errors.append(q + ': partial support needs bounded evidence or test')
            if result['outcome'] == 'UNSUPPORTED' and not (result['evidence_refs'] or result['test_refs']):
                errors.append(q + ': unsupported needs failure evidence or test')
    for challenge in instance['l3_challenges']:
        p = f"l3.{challenge['control_id']}"
        ref(challenge['compromised_function_ref'], target, p + '.compromised_function_ref')
        refs(challenge['surviving_root_refs'], target, p + '.surviving_root_refs')
        refs(challenge['test_refs'], 'tests', p + '.test_refs')
        refs(challenge['challenge_evidence_refs'], 'evidence', p + '.challenge_evidence_refs')
        if challenge['compromised_function_ref'] in challenge['surviving_root_refs'] or not challenge['surviving_root_refs']:
            errors.append(p + ': survivor missing or same as compromised function')
        if challenge['outcome'] == 'SUPPORTED' and (not challenge['test_refs'] or not challenge['challenge_evidence_refs'] or any(groups['tests'].get(tid, {}).get('result') != 'PASS' for tid in challenge['test_refs'])):
            errors.append(p + ': supported L3 challenge lacks passed test and evidence')
    if instance['profile_decisions']['target_assurance'] == 'L3':
        expected = {x['control_id'] for x in assessed if x['applicability'] == 'APPLICABLE'}
        actual = [x['control_id'] for x in instance['l3_challenges']]
        if set(actual) != expected or len(actual) != len(expected):
            errors.append('l3_challenges: must cover every applicable control exactly once')
    for finding in instance['findings']:
        p = f"finding.{finding['id']}"
        if finding['predicate_ref'] not in predicates: errors.append(p + ': unknown predicate')
        ref(finding['actual_subject_ref'], actor, p + '.actual_subject_ref')
        refs(finding['evidence_refs'], 'evidence', p + '.evidence_refs')
        ref(finding['owner_decision_ref'], 'owner_decisions', p + '.owner_decision_ref')
    for residual in instance['residuals']:
        ref(residual['loss_ref'], 'loss', f"residual.{residual['id']}.loss_ref")
        ref(residual['owner_decision_ref'], 'owner_decisions', f"residual.{residual['id']}.owner_decision_ref")
    for exception in instance['exceptions']:
        p = f"exception.{exception['id']}"
        if exception['control_id'] not in controls or predicates.get(exception['predicate_ref'], (None,))[0] != exception['control_id']:
            errors.append(p + ': control/predicate mismatch')
        ref(exception['owner_decision_ref'], 'owner_decisions', p + '.owner_decision_ref')
        ref(exception['residual_ref'], 'residuals', p + '.residual_ref')
    claim = instance['claim']
    ref(claim['accepted_by_decision_ref'], 'owner_decisions', 'claim.accepted_by_decision_ref')
    refs(claim['subject_refs'], actor, 'claim.subject_refs')
    refs(claim['loss_refs'], 'loss', 'claim.loss_refs')
    refs(claim['dependent_transition_refs'], 'transitions', 'claim.dependent_transition_refs')
    for pred in claim['relied_on_predicate_refs']:
        if pred not in predicates: errors.append(f'claim: unknown predicate {pred}')
    if claim['target_assurance'] != instance['profile_decisions']['target_assurance']:
        errors.append('claim: target assurance differs from profile decision')
    if claim['outcome'] == 'SUPPORTED':
        owner = groups['owner_decisions'].get(claim['accepted_by_decision_ref'], {})
        if not owner.get('accepted'):
            errors.append('claim: supported outcome lacks accepted owner decision')
        if instance['actual_scope']['unknown_edges']:
            errors.append('claim: unknown edges preclude supported whole-workflow claim')
        if any(x['status'] in ('OPEN', 'UNKNOWN') for x in instance['findings']):
            errors.append('claim: open or unknown finding precludes supported claim')
        for row in assessed:
            if row['applicability'] == 'UNKNOWN': errors.append(f"claim: unknown applicability {row['control_id']}")
            if row['applicability'] == 'APPLICABLE':
                if any(d['kind'] == 'prerequisite' and d['decision'] == 'UNKNOWN' for d in row['dependency_decisions']):
                    errors.append(f"claim: unresolved prerequisite for {row['control_id']}")
                for result in row['predicate_results']:
                    if result['outcome'] != 'SUPPORTED' or LEVEL[result['assessed_level']] < LEVEL[claim['target_assurance']]:
                        errors.append(f"claim: {result['predicate_id']} lacks supported target-level result")
        if claim['target_assurance'] == 'L3' and any(x['outcome'] != 'SUPPORTED' for x in instance['l3_challenges']):
            errors.append('claim: L3 challenges incomplete')
    return errors


def fresh(ev: dict, checked: datetime) -> bool:
    return _time(ev['collected_at']) <= checked <= _time(ev['expires_at'])


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('instances', nargs='+', type=Path)
    args = parser.parse_args()
    failed = False
    for path in args.instances:
        issues = validate_instance(_read(path))
        if issues:
            failed = True
            print(f'{path}: {len(issues)} error(s)')
            for issue in issues: print('  ' + issue)
        else:
            print(f'{path}: valid modeled joins (not an assurance verdict)')
    return int(failed)


if __name__ == '__main__':
    sys.exit(main())
