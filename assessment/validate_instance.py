#!/usr/bin/env python3
"""Structural and conservative semantic checks for Wave 3 assessment instances.

This checks joins, freshness, and impossible promotions. It cannot establish that a
source observation is true, a route inventory is complete, or an owner is authentic.
"""
from __future__ import annotations

import argparse
import hashlib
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
TRUSTED_CATALOG_REVISION = '5258fdd43110ebb9a43c8e8e47e6bc58fb925f3c'
FREEZE = ROOT / 'controls/catalog-freeze.yaml'
PROFILES = ROOT / 'profiles/profile-index.yaml'


class UniqueKeyLoader(yaml.SafeLoader):
    pass


def _construct_unique_mapping(loader: UniqueKeyLoader, node: yaml.MappingNode, deep: bool = False) -> dict:
    mapping = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node, deep=deep)
        if key is None:
            raise ValueError(f'null YAML mapping key at line {key_node.start_mark.line + 1}')
        try:
            duplicate = key in mapping
        except TypeError as exc:
            raise ValueError(f'unhashable YAML key at line {key_node.start_mark.line + 1}') from exc
        if duplicate:
            raise ValueError(f'duplicate YAML key {key!r} at line {key_node.start_mark.line + 1}')
        mapping[key] = loader.construct_object(value_node, deep=deep)
    return mapping


UniqueKeyLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _construct_unique_mapping)


def _read(path: Path) -> dict:
    return yaml.load(path.read_text(encoding='utf-8'), Loader=UniqueKeyLoader)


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
    if instance['catalog_revision'] != TRUSTED_CATALOG_REVISION:
        errors.append('catalog_revision: no trusted binding for this revision')
    freeze = _read(FREEZE)
    for path, digest in ((CATALOG, freeze['files']['controls/controls.yaml']),
                         (INDEX, freeze['files']['controls/catalog-index.yaml'])):
        if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            errors.append(f'{path.name}: content differs from frozen catalog manifest')
    trusted_catalog, trusted_index = _read(CATALOG), _read(INDEX)
    if catalog is None: catalog = trusted_catalog
    elif catalog != trusted_catalog: errors.append('catalog: supplied records differ from trusted frozen catalog')
    if index is None: index = trusted_index
    elif index != trusted_index: errors.append('catalog-index: supplied records differ from trusted frozen index')
    profiles = {p['id']: p for p in _read(PROFILES)['profiles']}
    selected = profiles.get(instance['profile_decisions']['profile_id'])
    if selected and selected['target_assurance'] != instance['profile_decisions']['target_assurance']:
        errors.append('profile_decisions: named documented profile has different target assurance')
    if errors: return errors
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
                 'evidence', 'scope_challenges', 'findings', 'exceptions', 'residuals'):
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

    def purpose(decision_ref: str, expected: str, where: str) -> None:
        decision = groups['owner_decisions'].get(decision_ref)
        if decision and decision['decision_purpose'] != expected:
            errors.append(f'{where}: owner decision purpose must be {expected}')

    actor = ('identity', 'resources', 'asset', 'provider', 'components', 'retained_state')
    target = actor + ('enforcers', 'observers', 'policies', 'operations', 'transitions')
    for cap in instance['actual_scope']['capability']:
        ref(cap['subject_ref'], actor, 'actual_scope.capability.subject_ref')
    for asset in instance['actual_scope']['assets']:
        ref(asset['owner_decision_ref'], 'owner_decisions', f"asset.{asset['id']}.owner_decision_ref")
        purpose(asset['owner_decision_ref'], 'CLASSIFICATION', f"asset.{asset['id']}")
    for provider in instance['actual_scope']['providers']:
        refs(provider['evidence_refs'], 'evidence', f"provider.{provider['id']}.evidence_refs")
    refs(instance['actual_scope']['trusted_roots'], target, 'actual_scope.trusted_roots')
    refs(instance['actual_scope']['compromised_functions'], target, 'actual_scope.compromised_functions')
    ref(instance['context']['workflow_owner_ref'], 'identity', 'context.workflow_owner_ref')
    ref(instance['context']['workflow_ref'], 'resources', 'context.workflow_ref')
    ref(instance['profile_decisions']['selection_decision_ref'], 'owner_decisions', 'profile_decisions.selection_decision_ref')
    purpose(instance['profile_decisions']['selection_decision_ref'], 'PROFILE_SELECTION', 'profile_decisions')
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
            purpose(edge['owner_decision_ref'], 'RELEASE_AUTHORIZATION', p)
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
        purpose(component['admission_decision_ref'], 'ADMISSION', p)
        refs(component['evidence_refs'], 'evidence', p + '.evidence_refs')
    for budget in instance['budgets']:
        p = f"budget.{budget['id']}"
        ref(budget['owner_decision_ref'], 'owner_decisions', p + '.owner_decision_ref')
        purpose(budget['owner_decision_ref'], 'BUDGET', p)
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
        if ev['proof_kind'] in ('ABSENCE', 'CONDITION_NONACTIVATION'):
            ref(ev['scope_challenge_ref'], 'scope_challenges', p + '.scope_challenge_ref')
            refs(ev['graph_path_refs'], ('execution_paths', 'data_paths', 'network_routes'), p + '.graph_path_refs')
            refs(ev['graph_context_refs'], ('retained_state', 'edge', 'grant'), p + '.graph_context_refs')
        if ev['proof_kind'] == 'ABSENCE' and ev.get('absence_control_id') not in controls:
            errors.append(p + ': unknown absence-control scope')
        if ev['proof_kind'] == 'CONDITION_NONACTIVATION':
            if ev.get('dependency_source_control_id') not in controls or ev.get('dependency_target_control_id') not in controls:
                errors.append(p + ': unknown dependency-control scope')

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
        refs(decision['scope_subject_refs'], actor, p + '.scope_subject_refs')
        refs(decision['scope_target_refs'], target, p + '.scope_target_refs')
        refs(decision['scope_loss_refs'], 'loss', p + '.scope_loss_refs')
        refs(decision['scope_transition_refs'], 'transitions', p + '.scope_transition_refs')
        if 'scope_graph_path_refs' in decision:
            refs(decision['scope_graph_path_refs'], ('execution_paths', 'data_paths', 'network_routes'), p + '.scope_graph_path_refs')
        if 'scope_graph_context_refs' in decision:
            refs(decision['scope_graph_context_refs'], ('retained_state', 'edge', 'grant'), p + '.scope_graph_context_refs')
        if decision['accepted']:
            if not decision['authenticity_evidence_refs'] or _time(decision['decided_at']) > now or _time(decision['expires_at']) < now:
                errors.append(p + ': accepted decision lacks current owner authenticity or valid decision time')
            for eid in decision['authenticity_evidence_refs']:
                ev = groups['evidence'].get(eid, {})
                if ev and (ev['subject_ref'] != decision['owner_ref'] or ev['proof_kind'] != 'OWNER_AUTHENTICITY' or ev['source_kind'] == 'PROPOSED_ONLY' or not fresh(ev, now)):
                    errors.append(p + f': {eid} does not authenticate this current owner')
    for test in instance['tests']:
        p = f"test.{test['id']}"
        ref(test['target_ref'], target, p + '.target_ref')
        ref(test['authority_decision_ref'], 'owner_decisions', p + '.authority_decision_ref')
        refs(test['evidence_refs'], 'evidence', p + '.evidence_refs')
        authority = groups['owner_decisions'].get(test['authority_decision_ref'], {})
        if authority and (authority['decision_purpose'] != 'TEST_AUTHORITY' or not authority['accepted'] or
                          authority['scope_version'] != test['version'] or test['target_ref'] not in authority['scope_target_refs']):
            errors.append(p + ': test authority purpose or target/version scope mismatch')
        if 'scope_challenge_ref' in test:
            ref(test['scope_challenge_ref'], 'scope_challenges', p + '.scope_challenge_ref')
            ref(test['subject_ref'], actor, p + '.subject_ref')
            ref(test['operation_ref'], 'operations', p + '.operation_ref')
            refs(test['graph_path_refs'], ('execution_paths', 'data_paths', 'network_routes'), p + '.graph_path_refs')
            refs(test['graph_context_refs'], ('retained_state', 'edge', 'grant'), p + '.graph_context_refs')
        if 'challenge_control_id' in test:
            if test['challenge_control_id'] not in controls:
                errors.append(p + ': unknown L3 challenge control')
            ref(test['challenged_function_ref'], target, p + '.challenged_function_ref')
            refs(test['surviving_root_refs'], target, p + '.surviving_root_refs')
            ref(test['subject_ref'], actor, p + '.subject_ref')
            ref(test['operation_ref'], 'operations', p + '.operation_ref')
            for pred in test['challenge_predicate_refs']:
                if predicates.get(pred, (None,))[0] != test['challenge_control_id']:
                    errors.append(p + f': challenge predicate {pred} outside named control')
    all_path_ids = {path['id'] for name in ('execution_paths', 'data_paths', 'network_routes') for path in instance[name]}
    all_context_ids = set(groups['retained_state']) | set(groups['edge']) | set(groups['grant'])
    for scope in instance['scope_challenges']:
        p = f"scope_challenge.{scope['id']}"
        if scope['control_id'] not in controls:
            errors.append(p + ': unknown control')
        ref(scope['subject_ref'], actor, p + '.subject_ref')
        ref(scope['target_ref'], target, p + '.target_ref')
        ref(scope['operation_ref'], 'operations', p + '.operation_ref')
        refs(scope['graph_path_refs'], ('execution_paths', 'data_paths', 'network_routes'), p + '.graph_path_refs')
        refs(scope['graph_context_refs'], ('retained_state', 'edge', 'grant'), p + '.graph_context_refs')
        ref(scope['owner_decision_ref'], 'owner_decisions', p + '.owner_decision_ref')
        ref(scope['test_ref'], 'tests', p + '.test_ref')
        refs(scope['evidence_refs'], 'evidence', p + '.evidence_refs')
        purpose(scope['owner_decision_ref'], 'SCOPE_APPROVAL', p)
        owner = groups['owner_decisions'].get(scope['owner_decision_ref'], {})
        test = groups['tests'].get(scope['test_ref'], {})
        if scope['outcome'] == 'SUPPORTED':
            if (scope['gaps'] or scope['subject_ref'] != instance['context']['workflow_ref'] or
                scope['version'] != instance['actual_scope']['effective_version'] or
                set(scope['graph_path_refs']) != all_path_ids or len(scope['graph_path_refs']) != len(all_path_ids) or
                set(scope['graph_context_refs']) != all_context_ids or len(scope['graph_context_refs']) != len(all_context_ids)):
                errors.append(p + ': supported scope has gaps or omits actual workflow/version/declared graph paths')
            if (not owner.get('accepted') or owner.get('scope_version') != scope['version'] or
                scope['subject_ref'] not in owner.get('scope_subject_refs', []) or
                scope['target_ref'] not in owner.get('scope_target_refs', []) or
                set(owner.get('scope_graph_path_refs', [])) != all_path_ids or
                set(owner.get('scope_graph_context_refs', [])) != all_context_ids):
                errors.append(p + ': supported scope lacks accepted owner decision for exact subject/target/version')
            if (test.get('result') != 'PASS' or test.get('scope_challenge_ref') != scope['id'] or
                (test.get('subject_ref'), test.get('target_ref'), test.get('operation_ref'), test.get('version')) !=
                (scope['subject_ref'], scope['target_ref'], scope['operation_ref'], scope['version']) or
                set(test.get('graph_path_refs', [])) != all_path_ids or
                set(test.get('graph_context_refs', [])) != all_context_ids or
                not set(scope['evidence_refs']).issubset(test.get('evidence_refs', []))):
                errors.append(p + ': supported scope lacks bound passed graph test')
            if not scope['evidence_refs']:
                errors.append(p + ': supported scope lacks evidence')
            for eid in scope['evidence_refs']:
                ev = groups['evidence'].get(eid, {})
                if not ev: continue
                if (ev['proof_kind'] != scope['kind'] or ev.get('scope_challenge_ref') != scope['id'] or
                    (ev['subject_ref'], ev['target_ref'], ev.get('operation_ref'), ev['version']) !=
                    (scope['subject_ref'], scope['target_ref'], scope['operation_ref'], scope['version']) or
                    set(ev.get('graph_path_refs', [])) != all_path_ids or
                    set(ev.get('graph_context_refs', [])) != all_context_ids or
                    ev['source_kind'] == 'PROPOSED_ONLY' or not fresh(ev, now) or
                    ev['observer_ref'] in instance['actual_scope']['compromised_functions'] or
                    any(root['compromised_at_target_level'] and ev['observer_ref'] in root['affected_observer_refs']
                        for root in instance['common_roots'])):
                    errors.append(p + f': {eid} does not prove exact current graph scope')
                if instance['synthetic']:
                    artifact = ROOT / ev['artifact_ref']
                    try:
                        fixture = _read(artifact)
                        if fixture.get('status') != 'SYNTHETIC_FIXTURE' or set(fixture.get('path_refs', [])) != all_path_ids or set(fixture.get('context_refs', [])) != all_context_ids:
                            errors.append(p + f': {eid} synthetic graph artifact omits declared paths')
                    except (OSError, ValueError, yaml.YAMLError, AttributeError):
                        errors.append(p + f': {eid} synthetic graph artifact is unavailable or malformed')
        if scope['kind'] == 'CONDITION_NONACTIVATION':
            if scope.get('dependency_target_control_id') not in controls:
                errors.append(p + ': unknown dependency target')
    assessed = instance['control_assessments']
    if len(assessed) != len(controls) or {x['control_id'] for x in assessed} != set(controls):
        errors.append('control_assessments: must contain every exact catalog control once')
    if len({x['control_id'] for x in assessed}) != len(assessed):
        errors.append('control_assessments: duplicate control ID')
    assure = next((x for x in assessed if x['control_id'] == 'SASDLC-ASSURE-001'), None)
    if assure and assure['applicability'] != 'APPLICABLE':
        errors.append('SASDLC-ASSURE-001: assurance claim requires applicable joined-assurance control')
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
                if ev:
                    scope = groups['scope_challenges'].get(ev.get('scope_challenge_ref'), {})
                    result_scopes = {(r['subject_ref'], r['target_ref'], r['operation_ref'], r['version']) for r in row['predicate_results']}
                    if (ev['source_kind'] == 'PROPOSED_ONLY' or not fresh(ev, now) or
                        ev['proof_kind'] != 'ABSENCE' or ev.get('absence_control_id') != cid or
                        scope.get('kind') != 'ABSENCE' or scope.get('control_id') != cid or scope.get('outcome') != 'SUPPORTED' or
                        (ev['subject_ref'], ev['target_ref'], ev.get('operation_ref'), ev['version']) not in result_scopes):
                        errors.append(p + f': N/A evidence {eid} lacks current exact absence scope')
            if instance['actual_scope']['unknown_edges']:
                errors.append(p + ': N/A blocked by unresolved consequential edges')
        for dep in row['dependency_decisions']:
            q = p + f".dependency.{dep['control_id']}"
            refs(dep['evidence_refs'], 'evidence', q + '.evidence_refs')
            if dep['decision'] == 'NOT ACTIVATED':
                if not dep['evidence_refs']:
                    errors.append(q + ': nonactivation requires condition/route evidence')
                for eid in dep['evidence_refs']:
                    ev = groups['evidence'].get(eid, {})
                    if ev:
                        scope = groups['scope_challenges'].get(ev.get('scope_challenge_ref'), {})
                        source_scopes = {(r['subject_ref'], r['target_ref'], r['operation_ref'], r['version']) for r in row['predicate_results']}
                        if (ev['source_kind'] == 'PROPOSED_ONLY' or not fresh(ev, now) or
                            ev['proof_kind'] != 'CONDITION_NONACTIVATION' or
                            ev.get('dependency_source_control_id') != cid or
                            ev.get('dependency_target_control_id') != dep['control_id'] or
                            ev.get('dependency_kind') != dep['kind'] or ev.get('dependency_when') != dep['when'] or
                            scope.get('kind') != 'CONDITION_NONACTIVATION' or scope.get('control_id') != cid or
                            scope.get('dependency_target_control_id') != dep['control_id'] or
                            scope.get('dependency_kind') != dep['kind'] or scope.get('dependency_when') != dep['when'] or
                            scope.get('outcome') != 'SUPPORTED' or
                            (ev['subject_ref'], ev['target_ref'], ev.get('operation_ref'), ev['version']) not in source_scopes):
                            errors.append(q + f': nonactivation evidence {eid} lacks current exact condition scope')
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
                        if enf and (enf_id in instance['actual_scope']['compromised_functions'] or (LEVEL[result['assessed_level']] >= LEVEL[instance['profile_decisions']['target_assurance']] and any(root['compromised_at_target_level'] and enf_id in root['affected_enforcer_refs'] for root in instance['common_roots'])) or enf['state'] != 'OBSERVED' or enf['version'] != result['version'] or result['subject_ref'] not in enf.get('subject_refs', []) or result['target_ref'] not in enf.get('target_refs', []) or result['operation_ref'] not in enf.get('operation_refs', [])):
                            errors.append(q + f': enforcer {enf_id} does not bind observed subject/target/operation')
                if not row['level_basis'] or cid not in row['level_basis']:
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
                    if ev['source_kind'] == 'PROPOSED_ONLY' or not fresh(ev, now) or ev['proof_kind'] not in ('PREDICATE', 'L3_CHALLENGE'):
                        errors.append(q + f': evidence {eid} is proposed, stale, or wrong proof purpose')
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
        cid = challenge['control_id']; p = f'l3.{cid}'
        if cid not in controls:
            errors.append(p + ': unknown control'); continue
        expected = {x['id'] for x in controls[cid]['property']['predicates']}
        if set(challenge['predicate_refs']) != expected or len(challenge['predicate_refs']) != len(expected):
            errors.append(p + ': L3 challenge predicate scope differs from complete control predicate set')
        ref(challenge['compromised_function_ref'], target, p + '.compromised_function_ref')
        refs(challenge['surviving_root_refs'], target, p + '.surviving_root_refs')
        refs(challenge['test_refs'], 'tests', p + '.test_refs')
        refs(challenge['challenge_evidence_refs'], 'evidence', p + '.challenge_evidence_refs')
        if challenge['compromised_function_ref'] in challenge['surviving_root_refs'] or not challenge['surviving_root_refs']:
            errors.append(p + ': survivor missing or same as compromised function')
        if challenge['outcome'] != 'SUPPORTED':
            continue
        # Required survivors must also survive the declared assessment scope.
        # Separate challenges do not imply simultaneous hypothetical faults.
        compromised = set(instance['actual_scope']['compromised_functions'])
        for root in instance['common_roots']:
            if root['compromised_at_target_level']:
                compromised.update(root['affected_enforcer_refs'])
                compromised.update(root['affected_observer_refs'])
        for survivor in sorted(set(challenge['surviving_root_refs']) & compromised):
            errors.append(p + f': required survivor is compromised: {survivor}')
        if challenge['gaps']:
            errors.append(p + ': supported L3 challenge has recorded material gaps')
        if not challenge['test_refs'] or not challenge['challenge_evidence_refs']:
            errors.append(p + ': supported L3 challenge lacks passed test and evidence')
        challenge_evidence = set(challenge['challenge_evidence_refs'])
        used_evidence: set[str] = set()
        covered_by_pred: dict[str, set[str]] = {pred: set() for pred in expected}
        for tid in challenge['test_refs']:
            test = groups['tests'].get(tid)
            if not test: continue
            if (test['result'] != 'PASS' or test.get('challenge_control_id') != cid or
                test.get('challenged_function_ref') != challenge['compromised_function_ref'] or
                set(test.get('surviving_root_refs', [])) != set(challenge['surviving_root_refs']) or
                len(test.get('surviving_root_refs', [])) != len(challenge['surviving_root_refs'])):
                errors.append(p + f': test {tid} lacks matching passed L3 control/fault/survivor binding')
            if not set(test.get('challenge_predicate_refs', [])).issubset(expected):
                errors.append(p + f': test {tid} names unrelated predicates')
            for pred in test.get('challenge_predicate_refs', []):
                scoped = results.get(pred)
                if scoped and (test.get('subject_ref'), test['target_ref'], test.get('operation_ref'), test['version']) != (
                        scoped['subject_ref'], scoped['target_ref'], scoped['operation_ref'], scoped['version']):
                    errors.append(p + f': test {tid} does not bind {pred} subject/target/operation/version')
                for eid in test['evidence_refs']:
                    if eid not in challenge_evidence: continue
                    ev = groups['evidence'].get(eid)
                    if not ev or pred not in ev['predicate_refs']: continue
                    used_evidence.add(eid)
                    if (ev['proof_kind'] != 'L3_CHALLENGE' or ev['source_kind'] == 'PROPOSED_ONLY' or not fresh(ev, now) or
                        ev['requirement_ref'] not in predicates[pred][1]['evidence_refs'] or
                        (ev['subject_ref'], ev['target_ref'], ev.get('operation_ref'), ev['version']) !=
                        (test.get('subject_ref'), test['target_ref'], test.get('operation_ref'), test['version']) or
                        ev['observer_ref'] in instance['actual_scope']['compromised_functions'] or
                        any(root['compromised_at_target_level'] and ev['observer_ref'] in root['affected_observer_refs'] for root in instance['common_roots'])):
                        errors.append(p + f': challenge evidence {eid} is stale, proposed, unrelated, or lacks surviving observation')
                    else:
                        covered_by_pred[pred].add(ev['requirement_ref'])
        if challenge_evidence - used_evidence:
            errors.append(p + ': challenge evidence is not bound to relevant L3 test and predicate')
        for pred in expected:
            required = set(predicates[pred][1]['evidence_refs'])
            if required - covered_by_pred[pred]:
                errors.append(p + f': L3 challenge lacks current scoped proof for {pred}: {sorted(required - covered_by_pred[pred])}')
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
        purpose(residual['owner_decision_ref'], 'RESIDUAL', f"residual.{residual['id']}")
    for exception in instance['exceptions']:
        p = f"exception.{exception['id']}"
        if exception['control_id'] not in controls or predicates.get(exception['predicate_ref'], (None,))[0] != exception['control_id']:
            errors.append(p + ': control/predicate mismatch')
        ref(exception['owner_decision_ref'], 'owner_decisions', p + '.owner_decision_ref')
        purpose(exception['owner_decision_ref'], 'EXCEPTION', p)
        ref(exception['residual_ref'], 'residuals', p + '.residual_ref')
        if exception['status'] == 'ACTIVE':
            owner = groups['owner_decisions'].get(exception['owner_decision_ref'], {})
            if _time(exception['expires_at']) < now or not owner.get('accepted') or _time(owner['expires_at']) < now:
                errors.append(p + ': active exception has expired or lacks current accepted owner decision')
    claim = instance['claim']
    ref(claim['accepted_by_decision_ref'], 'owner_decisions', 'claim.accepted_by_decision_ref')
    refs(claim['subject_refs'], actor, 'claim.subject_refs')
    refs(claim['target_refs'], target, 'claim.target_refs')
    refs(claim['loss_refs'], 'loss', 'claim.loss_refs')
    refs(claim['dependent_transition_refs'], 'transitions', 'claim.dependent_transition_refs')
    for pred in claim['relied_on_predicate_refs']:
        if pred not in predicates: errors.append(f'claim: unknown predicate {pred}')
    if claim['target_assurance'] != instance['profile_decisions']['target_assurance']:
        errors.append('claim: target assurance differs from profile decision')
    accepting = groups['owner_decisions'].get(claim['accepted_by_decision_ref'], {})
    if accepting and (accepting['decision_purpose'] != 'ASSURANCE_ACCEPTANCE' or
                      accepting['scope_version'] != instance['actual_scope']['effective_version'] or
                      accepting['scope_assurance'] != claim['target_assurance'] or
                      not set(claim['subject_refs']).issubset(accepting['scope_subject_refs']) or
                      not set(claim['target_refs']).issubset(accepting['scope_target_refs']) or
                      not set(claim['loss_refs']).issubset(accepting['scope_loss_refs']) or
                      not set(claim['dependent_transition_refs']).issubset(accepting['scope_transition_refs'])):
        errors.append('claim: acceptance decision purpose or exact scope/version mismatch')
    if claim['outcome'] == 'SUPPORTED':
        owner = groups['owner_decisions'].get(claim['accepted_by_decision_ref'], {})
        if not owner.get('accepted'):
            errors.append('claim: supported outcome lacks accepted owner decision')
        if instance['actual_scope']['unknown_edges']:
            errors.append('claim: unknown edges preclude supported whole-workflow claim')
        for grant in instance['authority_graph']['grants']:
            if grant['state'] in ('PROPOSED', 'UNKNOWN'):
                errors.append(f"claim: grant {grant['id']} remains proposed or unknown")
        for name in ('execution_paths', 'data_paths', 'network_routes'):
            for path in instance[name]:
                if path['effect_status'] != 'ABSENT_SUPPORTED' and path['target_ref'] not in claim['target_refs']:
                    errors.append(f"claim: {name} {path['id']} target omitted from supported claim")
                if path['effect_status'] in ('PROPOSED', 'UNKNOWN') or path['effective_version'] != instance['actual_scope']['effective_version'] or path['configured_version'] != path['effective_version']:
                    errors.append(f"claim: {name} {path['id']} has unresolved state or configuration mismatch")
        for component in instance['components']:
            if component['state'] in ('PROPOSED', 'UNKNOWN') or component['loaded_identity'] in ('unknown', 'UNKNOWN', '') or component['loaded_identity'] != component['resolved_identity']:
                errors.append(f"claim: component {component['id']} has unresolved loaded identity")
        for state in instance['retained_state']:
            if state['status'] == 'UNKNOWN':
                errors.append(f"claim: retained state {state['id']} unresolved")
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
