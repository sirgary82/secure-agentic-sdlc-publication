#!/usr/bin/env python3
"""Mutation checks for assessment joins and impossible assurance promotions."""
from copy import deepcopy
from pathlib import Path
import unittest
import tempfile
import yaml
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from validate_instance import validate_instance, _read

ROOT = Path(__file__).resolve().parents[1]
CATALOG = yaml.safe_load((ROOT / 'controls/controls.yaml').read_text())
INDEX = yaml.safe_load((ROOT / 'controls/catalog-index.yaml').read_text())
EXAMPLES = ROOT / 'assessment/examples'


def example(name='standard-enterprise-l1'):
    return yaml.safe_load((EXAMPLES / f'{name}.yaml').read_text())


def row(instance, control='SASDLC-IDENTITY-001'):
    return next(x for x in instance['control_assessments'] if x['control_id'] == control)


def result(instance, predicate='IDENTITY-P1'):
    return next(x for x in row(instance, 'SASDLC-' + predicate.split('-')[0] + '-001')['predicate_results'] if x['predicate_id'] == predicate)


def supported_config_l3_fixture():
    x = example('high-security-product-l3')
    ch = next(c for c in x['l3_challenges'] if c['control_id'] == 'SASDLC-CONFIG-001')
    source = next(e for e in x['evidence'] if e['id'] == 'ev-config-stale')
    evidence_ids = []
    for pred in next(c for c in CATALOG['controls'] if c['id'] == 'SASDLC-CONFIG-001')['property']['predicates']:
        for req in pred['evidence_refs']:
            ev = deepcopy(source)
            ev['id'] = 'ev-l3-' + pred['id'].lower() + '-' + req.lower()
            ev['requirement_ref'] = req
            ev['predicate_refs'] = [pred['id']]
            ev['proof_kind'] = 'L3_CHALLENGE'
            ev['target_ref'] = 'release-service'
            ev['operation_ref'] = 'op-dependent'
            ev['observer_ref'] = 'obs-issuer'
            ev['collected_at'] = '2026-09-27T12:00:00Z'
            ev['expires_at'] = '2026-10-27T12:00:00Z'
            ev['result'] = 'Constructed finite CONFIG fault/survivor witness for ' + pred['id']
            x['evidence'].append(ev); evidence_ids.append(ev['id'])
    test = {'id': 'test-config-l3', 'procedure': 'Constructed single CONFIG fault with listed independent survivors.',
            'subject_ref': 'workflow', 'target_ref': 'release-service', 'operation_ref': 'op-dependent',
            'version': 'synthetic-v1', 'authority_decision_ref': 'dec-test',
            'expected': 'All finite CONFIG cases satisfy named predicate under one added fault.',
            'observed': 'Constructed fixture cases pass for only this finite fault model.', 'result': 'PASS',
            'evidence_refs': evidence_ids, 'challenge_control_id': 'SASDLC-CONFIG-001',
            'challenge_predicate_refs': ['CONFIG-P1', 'CONFIG-P2'],
            'challenged_function_ref': ch['compromised_function_ref'], 'surviving_root_refs': list(ch['surviving_root_refs'])}
    x['tests'].append(test)
    ch['test_refs'] = ['test-config-l3']; ch['challenge_evidence_refs'] = evidence_ids; ch['outcome'] = 'SUPPORTED'
    ch['gaps'] = []
    return x


def supported_graph_scope_fixture(kind='ABSENCE'):
    x = example(); x['actual_scope']['unknown_edges'] = []
    paths = [p['id'] for name in ('execution_paths', 'data_paths', 'network_routes') for p in x[name]]
    context = [r['id'] for r in x['retained_state']] + [r['id'] for r in x['authority_graph']['edges']] + [r['id'] for r in x['authority_graph']['grants']]
    owner = deepcopy(next(d for d in x['owner_decisions'] if d['id'] == 'dec-budget'))
    owner.update(id='dec-scope', decision_purpose='SCOPE_APPROVAL', target_ref='repo-pr', scope_target_refs=['repo-pr'], scope_graph_path_refs=paths, scope_graph_context_refs=context)
    x['owner_decisions'].append(owner)
    ev = deepcopy(next(e for e in x['evidence'] if e['id'] == 'ev-absent-build'))
    ev.update(id='ev-graph-scope', proof_kind=kind, subject_ref='workflow', target_ref='repo-pr',
              operation_ref='op-dependent', graph_path_refs=paths, graph_context_refs=context, scope_challenge_ref='scope-graph')
    if kind == 'ABSENCE':
        ev.update(absence_control_id='SASDLC-BUILD-001', requirement_ref='BUILD-E1', predicate_refs=['BUILD-P1'])
        cid = 'SASDLC-BUILD-001'
        build = row(x, cid); build['applicability'] = 'NOT APPLICABLE'
        build['rationale'] = 'Closed finite synthetic graph has no source-to-release-output transition.'
        for p in build['predicate_results']: p['outcome'] = 'NOT APPLICABLE'
        build['absence_evidence_refs'] = [ev['id']]
        extra = {}
    else:
        cid = 'SASDLC-CONFIG-001'
        dep = row(x, cid)['dependency_decisions'][0]
        dep['decision'] = 'NOT ACTIVATED'; dep['evidence_refs'] = [ev['id']]
        ev.update(dependency_source_control_id=cid, dependency_target_control_id=dep['control_id'],
                  dependency_kind=dep['kind'], dependency_when=dep['when'],
                  requirement_ref='CONFIG-E2', predicate_refs=['CONFIG-P1'])
        extra = {'dependency_target_control_id': dep['control_id'], 'dependency_kind': dep['kind'],
                 'dependency_when': dep['when']}
    x['evidence'].append(ev)
    x['tests'].append({'id': 'test-scope', 'procedure': 'Inspect closed finite graph and effect routes.',
        'subject_ref': 'workflow', 'target_ref': 'repo-pr', 'operation_ref': 'op-dependent',
        'version': 'synthetic-v1', 'authority_decision_ref': 'dec-test',
        'expected': 'Condition absent for the named control and graph.',
        'observed': 'Constructed closed graph has no named effect.', 'result': 'PASS',
        'evidence_refs': [ev['id']], 'scope_challenge_ref': 'scope-graph', 'graph_path_refs': paths, 'graph_context_refs': context})
    x['scope_challenges'].append({'id': 'scope-graph', 'kind': kind, 'control_id': cid,
        'subject_ref': 'workflow', 'target_ref': 'repo-pr', 'operation_ref': 'op-dependent',
        'version': 'synthetic-v1', 'graph_path_refs': paths, 'graph_context_refs': context,
        'owner_decision_ref': 'dec-scope', 'test_ref': 'test-scope', 'evidence_refs': [ev['id']],
        'outcome': 'SUPPORTED', 'gaps': [], **extra})
    return x


class InstanceValidationTests(unittest.TestCase):
    def check_bad(self, instance, marker):
        errors = validate_instance(instance, CATALOG, INDEX)
        self.assertTrue(any(marker in e for e in errors), [e[:220] for e in errors])

    def test_four_finite_examples(self):
        for name in ('standard-enterprise-l1', 'hardened-enterprise-l2', 'high-security-product-l3', 'local-isolated-development'):
            with self.subTest(name=name):
                self.assertEqual(validate_instance(example(name), CATALOG, INDEX), [])


    def test_supported_l3_challenge_finite_positive(self):
        self.assertEqual(validate_instance(supported_config_l3_fixture(), CATALOG, INDEX), [])

    def test_l3_supported_challenge_rejects_globally_compromised_survivor(self):
        x = supported_config_l3_fixture()
        ch = next(c for c in x['l3_challenges'] if c['control_id'] == 'SASDLC-CONFIG-001')
        survivor = ch['surviving_root_refs'][0]
        x['actual_scope']['compromised_functions'].append(survivor)
        self.check_bad(x, 'required survivor is compromised: ' + survivor)

    def test_l3_intact_survivor_does_not_mask_compromised_required_survivor(self):
        x = supported_config_l3_fixture()
        ch = next(c for c in x['l3_challenges'] if c['control_id'] == 'SASDLC-CONFIG-001')
        survivor = ch['surviving_root_refs'][0]
        ch['surviving_root_refs'].append('enf-identity-receiver')
        next(t for t in x['tests'] if t['id'] == 'test-config-l3')['surviving_root_refs'] = list(ch['surviving_root_refs'])
        self.assertEqual(validate_instance(x, CATALOG, INDEX), [])
        x['actual_scope']['compromised_functions'].append(survivor)
        self.check_bad(x, 'required survivor is compromised: ' + survivor)

    def test_l3_survivor_respects_declared_common_root_compromise(self):
        for kind, survivor in (('enforcer', 'enf-identity-receiver'), ('observer', 'obs-issuer')):
            with self.subTest(kind=kind):
                x = supported_config_l3_fixture()
                ch = next(c for c in x['l3_challenges'] if c['control_id'] == 'SASDLC-CONFIG-001')
                ch['surviving_root_refs'] = [survivor]
                next(t for t in x['tests'] if t['id'] == 'test-config-l3')['surviving_root_refs'] = [survivor]
                root = x['common_roots'][0]
                root['affected_enforcer_refs'] = [survivor] if kind == 'enforcer' else []
                root['affected_observer_refs'] = [survivor] if kind == 'observer' else []
                root['compromised_at_target_level'] = False
                self.assertEqual(validate_instance(x, CATALOG, INDEX), [])
                root['compromised_at_target_level'] = True
                self.check_bad(x, 'required survivor is compromised: ' + survivor)

    def test_l3_unsuccessful_challenge_can_record_compromised_survivor(self):
        x = supported_config_l3_fixture()
        ch = next(c for c in x['l3_challenges'] if c['control_id'] == 'SASDLC-CONFIG-001')
        x['actual_scope']['compromised_functions'].append(ch['surviving_root_refs'][0])
        ch['outcome'] = 'UNSUPPORTED'
        ch['gaps'] = ['The required survivor did not survive the declared compromise.']
        self.assertEqual(validate_instance(x, CATALOG, INDEX), [])
        self.assertEqual(x['claim']['outcome'], 'PARTIALLY SUPPORTED')

    def test_l3_different_challenges_do_not_imply_simultaneous_faults(self):
        x = supported_config_l3_fixture()
        config = next(c for c in x['l3_challenges'] if c['control_id'] == 'SASDLC-CONFIG-001')
        other = next(c for c in x['l3_challenges'] if c['control_id'] != 'SASDLC-CONFIG-001')
        # This separate hypothetical fault does not declare global compromise.
        other['compromised_function_ref'] = config['surviving_root_refs'][0]
        self.assertEqual(validate_instance(x, CATALOG, INDEX), [])

    def test_l3_challenge_rejects_stale_config_proof(self):
        x = supported_config_l3_fixture()
        next(e for e in x['evidence'] if e['id'].startswith('ev-l3-config-p1'))['expires_at'] = '2026-09-20T00:00:00Z'
        self.check_bad(x, 'challenge evidence')

    def test_l3_challenge_rejects_ordinary_identity_test(self):
        x = supported_config_l3_fixture(); ch = next(c for c in x['l3_challenges'] if c['control_id'] == 'SASDLC-CONFIG-001')
        ch['test_refs'] = ['test-identity']
        self.check_bad(x, 'lacks matching passed L3 control/fault/survivor binding')

    def test_l3_challenge_rejects_missing_fault_binding(self):
        x = supported_config_l3_fixture(); next(t for t in x['tests'] if t['id'] == 'test-config-l3').pop('challenged_function_ref')
        self.check_bad(x, "'challenged_function_ref' is a required property")

    def test_l3_challenge_rejects_missing_survivor_binding(self):
        x = supported_config_l3_fixture(); next(t for t in x['tests'] if t['id'] == 'test-config-l3')['surviving_root_refs'] = []
        self.check_bad(x, 'lacks matching passed L3 control/fault/survivor binding')

    def test_untrusted_catalog_revision(self):
        x = example(); x['catalog_revision'] = 'unrecognized-new-catalog'
        self.check_bad(x, 'no trusted binding for this revision')

    def test_known_profile_target_mismatch(self):
        x = example(); x['profile_decisions']['target_assurance'] = 'L3'; x['claim']['target_assurance'] = 'L3'
        self.check_bad(x, 'named documented profile has different target assurance')

    def test_duplicate_yaml_key_rejected_by_cli_loader(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'duplicate.yaml'; path.write_text('claim: one\nclaim: two\n')
            with self.assertRaisesRegex(ValueError, 'duplicate YAML key'):
                _read(path)

    def test_identity_evidence_cannot_make_build_na(self):
        x = example(); build = row(x, 'SASDLC-BUILD-001'); build['applicability'] = 'NOT APPLICABLE'
        build['absence_evidence_refs'] = ['ev-identity-e1']
        for p in build['predicate_results']: p['outcome'] = 'NOT APPLICABLE'
        self.check_bad(x, 'lacks current exact absence scope')

    def test_all_material_controls_cannot_be_na_for_a3_assurance(self):
        x = example()
        for item in x['control_assessments']:
            item['applicability'] = 'NOT APPLICABLE'; item['absence_evidence_refs'] = ['ev-identity-e1']
            for pred in item['predicate_results']: pred['outcome'] = 'NOT APPLICABLE'
            for dep in item['dependency_decisions']:
                dep['decision'] = 'NOT ACTIVATED'; dep['evidence_refs'] = ['ev-identity-e1']
        x['actual_scope']['unknown_edges'] = []; x['findings'] = []
        x['claim']['outcome'] = 'SUPPORTED'; x['claim']['accepted_by_decision_ref'] = 'dec-profile'
        self.check_bad(x, 'assurance claim requires applicable joined-assurance control')
        self.check_bad(x, 'acceptance decision purpose or exact scope/version mismatch')

    def test_identity_evidence_cannot_disable_dependency_condition(self):
        x = example(); dep = row(x)['dependency_decisions'][0]
        dep['decision'] = 'NOT ACTIVATED'; dep['evidence_refs'] = ['ev-identity-e1']
        self.check_bad(x, 'lacks current exact condition scope')

    def test_profile_decision_cannot_accept_assurance_claim(self):
        x = example(); x['claim']['accepted_by_decision_ref'] = 'dec-profile'
        self.check_bad(x, 'acceptance decision purpose or exact scope/version mismatch')

    def test_wrong_version_enforcer_cannot_support_identity(self):
        x = example(); next(e for e in x['registries']['enforcers'] if e['id'] == 'enf-identity-receiver')['version'] = 'old-v0'
        self.check_bad(x, 'does not bind observed subject/target/operation')

    def test_compromised_enforcer_cannot_support_identity(self):
        x = example(); x['actual_scope']['compromised_functions'].append('enf-identity-receiver')
        self.check_bad(x, 'does not bind observed subject/target/operation')

    def test_common_root_compromised_enforcer_cannot_support_identity(self):
        x = example(); root = x['common_roots'][0]
        root['compromised_at_target_level'] = True; root['affected_enforcer_refs'] = ['enf-identity-receiver']; root['affected_observer_refs'] = []
        self.check_bad(x, 'does not bind observed subject/target/operation')

    def test_whole_workflow_claim_rejects_proposed_effects(self):
        x = example(); x['claim']['outcome'] = 'SUPPORTED'
        self.check_bad(x, 'remains proposed or unknown')
        self.check_bad(x, 'has unresolved state or configuration mismatch')
        self.check_bad(x, 'has unresolved loaded identity')

    def test_workflow_reference_is_not_hard_coded(self):
        x = example()
        def rename(value):
            if isinstance(value, dict): return {k: rename(v) for k, v in value.items()}
            if isinstance(value, list): return [rename(v) for v in value]
            return 'case-workflow' if value == 'workflow' else value
        x = rename(x)
        self.assertEqual(validate_instance(x, CATALOG, INDEX), [])

    def test_claim_target_must_match_assurance_acceptance_scope(self):
        x = example(); x['claim']['target_refs'] = ['repo']
        self.check_bad(x, 'acceptance decision purpose or exact scope/version mismatch')

    def test_l3_supported_challenge_cannot_have_material_gap(self):
        x = supported_config_l3_fixture()
        next(c for c in x['l3_challenges'] if c['control_id'] == 'SASDLC-CONFIG-001')['gaps'] = ['One survivor untested.']
        self.check_bad(x, 'supported L3 challenge has recorded material gaps')

    def test_closed_finite_build_na_with_typed_absence_proof(self):
        self.assertEqual(validate_instance(supported_graph_scope_fixture(), CATALOG, INDEX), [])

    def test_closed_finite_nonactivation_with_typed_condition_scope(self):
        self.assertEqual(validate_instance(supported_graph_scope_fixture('CONDITION_NONACTIVATION'), CATALOG, INDEX), [])

    def test_relabeled_identity_proof_cannot_establish_build_absence(self):
        x = supported_graph_scope_fixture()
        ev = next(e for e in x['evidence'] if e['id'] == 'ev-graph-scope')
        ev['target_ref'] = 'identity-repo-service'; ev['operation_ref'] = 'op-identity-enroll'
        self.check_bad(x, 'does not prove exact current graph scope')

    def test_relabeled_identity_proof_cannot_disable_config_condition(self):
        x = supported_graph_scope_fixture('CONDITION_NONACTIVATION')
        ev = next(e for e in x['evidence'] if e['id'] == 'ev-graph-scope')
        ev['target_ref'] = 'identity-repo-service'; ev['operation_ref'] = 'op-identity-enroll'
        self.check_bad(x, 'does not prove exact current graph scope')

    def test_graph_scope_must_enumerate_all_declared_paths(self):
        x = supported_graph_scope_fixture()
        x['scope_challenges'][0]['graph_path_refs'].remove('path-recipient')
        self.check_bad(x, 'omits actual workflow/version/declared graph paths')

    def test_scope_evidence_requires_surviving_observer(self):
        for mode in ('direct', 'common-root'):
            with self.subTest(mode=mode):
                x = supported_graph_scope_fixture()
                ev = next(e for e in x['evidence'] if e['id'] == 'ev-graph-scope')
                observer = deepcopy(next(o for o in x['registries']['observers'] if o['id'] == ev['observer_ref']))
                observer['id'] = 'obs-scope-only'
                x['registries']['observers'].append(observer)
                ev['observer_ref'] = observer['id']
                if mode == 'direct':
                    x['actual_scope']['compromised_functions'].append(observer['id'])
                else:
                    x['common_roots'][0].update(affected_observer_refs=[observer['id']],
                        affected_enforcer_refs=[], compromised_at_target_level=True)
                self.check_bad(x, 'does not prove exact current graph scope')

    def test_scope_inventory_covers_state_and_authority(self):
        for kind in ('ABSENCE', 'CONDITION_NONACTIVATION'):
            for collection in ('retained_state', 'edges', 'grants'):
                with self.subTest(kind=kind, collection=collection):
                    x = supported_graph_scope_fixture(kind)
                    items = x['retained_state'] if collection == 'retained_state' else x['authority_graph'][collection]
                    added = deepcopy(items[0]); added['id'] = 'unexamined-' + collection
                    items.append(added)
                    self.check_bad(x, 'omits actual workflow/version/declared graph paths')

    def test_active_exception_expiry(self):
        x = example(); x['exceptions'][0]['expires_at'] = '2026-09-01T00:00:00Z'
        self.check_bad(x, 'active exception has expired')

    def test_purpose_mismatch_at_nonclaim_decision_sites(self):
        for name, mutate, marker in (
            ('asset', lambda x: x['actual_scope']['assets'][0].update(owner_decision_ref='dec-budget'), 'CLASSIFICATION'),
            ('budget', lambda x: x['budgets'][0].update(owner_decision_ref='dec-class'), 'BUDGET'),
            ('component', lambda x: x['components'][0].update(admission_decision_ref='dec-budget'), 'ADMISSION'),
            ('residual', lambda x: x['residuals'][0].update(owner_decision_ref='dec-profile'), 'RESIDUAL'),
            ('profile', lambda x: x['profile_decisions'].update(selection_decision_ref='dec-claim'), 'PROFILE_SELECTION'),
            ('exception', lambda x: x['exceptions'][0].update(owner_decision_ref='dec-budget'), 'EXCEPTION'),
        ):
            with self.subTest(name=name):
                x = example(); mutate(x); self.check_bad(x, f'purpose must be {marker}')
        x = example('high-security-product-l3')
        next(e for e in x['authority_graph']['edges'] if e['type'] == 'independent_authorization')['owner_decision_ref'] = 'dec-profile'
        self.check_bad(x, 'purpose must be RELEASE_AUTHORIZATION')

    def test_missing_control(self):
        x = example(); x['control_assessments'].pop()
        self.check_bad(x, 'too short')

    def test_duplicate_control(self):
        x = example(); x['control_assessments'].append(deepcopy(x['control_assessments'][0]))
        self.check_bad(x, 'duplicate control ID')

    def test_omitted_predicate(self):
        x = example(); row(x)['predicate_results'].pop()
        self.check_bad(x, 'normative predicate set')

    def test_changed_dependency_condition(self):
        x = example(); row(x)['dependency_decisions'][0]['when'] = 'attacker-chosen trigger'
        self.check_bad(x, 'catalog dependency decisions')

    def test_nonactivation_without_actual_evidence(self):
        x = example(); row(x)['dependency_decisions'][0]['decision'] = 'NOT ACTIVATED'
        self.check_bad(x, 'nonactivation requires condition/route evidence')

    def test_supported_wrong_subject(self):
        x = example(); result(x)['subject_ref'] = 'agent'
        self.check_bad(x, 'subject/target/operation/version mismatch')

    def test_supported_wrong_operation(self):
        x = example(); result(x)['operation_ref'] = 'op-dependent'
        self.check_bad(x, 'subject/target/operation/version mismatch')

    def test_supported_stale_evidence(self):
        x = example(); next(e for e in x['evidence'] if e['id'] == 'ev-identity-e1')['expires_at'] = '2026-09-20T00:00:00Z'
        self.check_bad(x, 'proposed, stale, or wrong proof purpose')

    def test_supported_proposed_only_evidence(self):
        x = example(); next(e for e in x['evidence'] if e['id'] == 'ev-identity-e1')['source_kind'] = 'PROPOSED_ONLY'
        self.check_bad(x, 'proposed, stale, or wrong proof purpose')

    def test_missing_required_evidence_requirement(self):
        x = example(); result(x)['evidence_refs'].remove('ev-identity-e2')
        self.check_bad(x, 'missing required evidence')

    def test_synthetic_cannot_claim_deployment_observation(self):
        x = example(); next(e for e in x['evidence'] if e['id'] == 'ev-identity-e1')['source_kind'] = 'OBSERVED_DEPLOYMENT'
        self.check_bad(x, 'synthetic instance cannot claim observed deployment')

    def test_unused_evidence_pair_must_match_predicate_requirements(self):
        x = example(); next(e for e in x['evidence'] if e['id'] == 'ev-owner-sponsor')['predicate_refs'] = ['IDENTITY-P2']
        self.check_bad(x, 'does not match evidence requirement control')

    def test_supported_predicate_needs_bound_enforcer(self):
        x = example(); row(x)['enforcement_refs'] = []
        self.check_bad(x, 'lacks declared actual enforcer')

    def test_enforcer_target_binding_survives(self):
        x = example(); e = next(y for y in x['registries']['enforcers'] if y['id'] == 'enf-identity-receiver'); e['target_refs'] = ['repo-pr']
        self.check_bad(x, 'does not bind observed subject/target/operation')

    def test_l3_predicate_support_needs_control_challenge_even_if_claim_partial(self):
        x = example('high-security-product-l3'); result(x)['assessed_level'] = 'L3'
        self.check_bad(x, 'L3 support lacks supported control-specific challenge')

    def test_dangling_even_when_partial_claim(self):
        x = example(); x['network_routes'][0]['observer_refs'] = ['missing-observer']
        self.check_bad(x, 'unresolved observers reference')

    def test_na_without_absence_evidence(self):
        x = example(); build = row(x, 'SASDLC-BUILD-001'); build['applicability'] = 'NOT APPLICABLE'
        for p in build['predicate_results']: p['outcome'] = 'NOT APPLICABLE'
        self.check_bad(x, 'N/A requires actual absence evidence')

    def test_owner_authenticity_wrong_subject(self):
        x = example(); next(e for e in x['evidence'] if e['id'] == 'ev-owner-sponsor')['subject_ref'] = 'agent'
        self.check_bad(x, 'does not authenticate this current owner')

    def test_unknown_edge_blocks_supported_claim(self):
        x = example(); x['claim']['outcome'] = 'SUPPORTED'
        self.check_bad(x, 'unknown edges preclude supported')

    def test_l3_not_promoted_from_l1_model(self):
        x = example('high-security-product-l3'); x['claim']['outcome'] = 'SUPPORTED'
        self.check_bad(x, 'lacks supported target-level result')
        self.check_bad(x, 'L3 challenges incomplete')

    def test_observed_independent_boundary_requires_real_veto(self):
        x = example('high-security-product-l3')
        edge = next(e for e in x['authority_graph']['edges'] if e['type'] == 'independent_authorization')
        edge['state'] = 'OBSERVED'
        self.check_bad(x, 'accepted owner decision and observed new grant')
        self.check_bad(x, 'cannot establish observed independent authorization')

    def test_mandatory_exception_waiver_rejected(self):
        x = example(); x['exceptions'][0]['mandatory_boundary_waiver'] = True
        self.check_bad(x, 'False was expected')

    def test_supporting_edge_cannot_replace_prerequisite_record(self):
        x = example(); row(x)['dependency_decisions'][0]['kind'] = 'supporting'
        self.check_bad(x, 'catalog dependency decisions')


if __name__ == '__main__':
    unittest.main()
