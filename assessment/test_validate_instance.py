#!/usr/bin/env python3
"""Mutation checks for assessment joins and impossible assurance promotions."""
from copy import deepcopy
from pathlib import Path
import unittest
import yaml
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from validate_instance import validate_instance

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


class InstanceValidationTests(unittest.TestCase):
    def check_bad(self, instance, marker):
        errors = validate_instance(instance, CATALOG, INDEX)
        self.assertTrue(any(marker in e for e in errors), [e[:220] for e in errors])

    def test_four_finite_examples(self):
        for name in ('standard-enterprise-l1', 'hardened-enterprise-l2', 'high-security-product-l3', 'local-isolated-development'):
            with self.subTest(name=name):
                self.assertEqual(validate_instance(example(name), CATALOG, INDEX), [])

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
        self.check_bad(x, 'proposed or stale')

    def test_supported_proposed_only_evidence(self):
        x = example(); next(e for e in x['evidence'] if e['id'] == 'ev-identity-e1')['source_kind'] = 'PROPOSED_ONLY'
        self.check_bad(x, 'proposed or stale')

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
