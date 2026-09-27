#!/usr/bin/env python3
"""Bounded synthetic transition checks; not deployment or concurrency validation.
Run: python3 composition_model.py --output composition_model_results.json
Only Python stdlib; no network, external commands, credentials or product calls.
"""
import argparse
import itertools
import json
from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class Ledger:
    limits: dict
    used: dict = field(default_factory=dict)
    pending: dict = field(default_factory=dict)
    outcomes: dict = field(default_factory=dict)
    effects: list = field(default_factory=list)
    fenced: set = field(default_factory=set)

    def total(self, scope):
        return self.used.get(scope, 0) + sum(
            amount for scopes, amount in self.pending.values() if scope in scopes)

    def fits(self, scopes, amount):
        return all(self.total(s) + amount <= self.limits[s] for s in scopes)

    def reserve(self, op, scopes, amount, stale_permission=False):
        if op in self.outcomes or op in self.pending or op in self.fenced:
            return False
        if not stale_permission and not self.fits(scopes, amount):
            return False
        self.pending[op] = (scopes, amount)
        return True

    def effect(self, op, receipt=True, bypass_fence=False):
        # Receiver idempotency and fencing are part of this model's trusted base.
        if op in self.outcomes:
            return self.outcomes[op]
        if (op in self.fenced and not bypass_fence) or op not in self.pending:
            return 'denied'
        scopes, amount = self.pending[op]
        self.effects.append({'operation': op, 'scopes': list(scopes), 'amount': amount})
        self.outcomes[op] = 'completed'
        if receipt:
            self.reconcile(op)
        return 'completed' if receipt else 'unknown_to_dispatcher'

    def reconcile(self, op):
        if op in self.outcomes and op in self.pending:
            scopes, amount = self.pending.pop(op)
            for scope in scopes:
                self.used[scope] = self.used.get(scope, 0) + amount

    def cancel_before_effect(self, op):
        if op in self.outcomes:
            self.reconcile(op)
        else:
            self.fenced.add(op)
            self.pending.pop(op, None)


def race(weak):
    rows = []
    for order in itertools.permutations(['check0', 'apply0', 'check1', 'apply1']):
        if any(order.index(f'check{i}') > order.index(f'apply{i}') for i in (0, 1)):
            continue
        ledger, snapshots = Ledger({'parent': 60, 'child0': 40, 'child1': 40}), {}
        for event in order:
            i = event[-1]
            scopes = ('parent', f'child{i}')
            if event.startswith('check'):
                snapshots[i] = ledger.fits(scopes, 35)
            elif snapshots[i]:
                ledger.reserve(i, scopes, 35, stale_permission=weak)
        rows.append({'schedule': list(order), 'reserved': ledger.total('parent'),
                     'violation': ledger.total('parent') > 60})
    return rows


def root_sequence(weak, amounts):
    ledger = Ledger({'service': 150, **{f'root{i}': 100 for i in range(len(amounts))}})
    admitted = []
    for i, amount in enumerate(amounts):
        scopes = (f'root{i}',) if weak else (f'root{i}', 'service')
        if ledger.reserve(str(i), scopes, amount):
            admitted.append(i)
            ledger.effect(str(i))
    return {'admitted_roots': admitted,
            'actual_service_use': sum(e['amount'] for e in ledger.effects)}


def unknown_outcome(weak):
    ledger = Ledger({'service': 100})
    ledger.reserve('first', ('service',), 80)
    ledger.effect('first', receipt=False)
    if weak:  # Dispatcher mistakes missing receipt/timeout for nonexecution.
        ledger.pending.pop('first')
    admitted = ledger.reserve('second', ('service',), 80)
    if admitted:
        ledger.effect('second')
    ledger.reconcile('first')
    ledger.reconcile('first')  # Duplicate settlement must not transfer twice.
    return {'second_admitted': admitted,
            'actual_use': sum(e['amount'] for e in ledger.effects),
            'accounted_use': ledger.total('service')}


def delayed_after_cancel(weak):
    ledger = Ledger({'service': 100})
    ledger.reserve('old', ('service',), 80)
    old_payload = ledger.pending['old']
    ledger.cancel_before_effect('old')
    ledger.reserve('new', ('service',), 80)
    ledger.effect('new')
    if weak:  # Late receiver ignores cancellation fence and old lease state.
        ledger.pending['old'] = old_payload
    outcome = ledger.effect('old', bypass_fence=weak)
    return {'late_outcome': outcome,
            'actual_use': sum(e['amount'] for e in ledger.effects)}


def replay(weak):
    ledger = Ledger({'service': 150})
    ledger.reserve('op', ('service',), 40)
    ledger.effect('op')
    if weak:  # Restart with effects retained remotely but local dedupe forgotten.
        ledger.outcomes.clear()
        ledger.reserve('op', ('service',), 40)
    ledger.effect('op')
    ledger.reconcile('op')
    return {'effect_count': len(ledger.effects), 'accounted_use': ledger.total('service')}


def ancestor_revocation(weak):
    parent = {'A': None, 'B': 'A', 'C': 'B', 'R': None}
    revoked = {'B'}
    effects = []
    for worker in ('C', 'R'):
        lineage, node = [], worker
        while node is not None:
            lineage.append(node)
            node = parent[node]
        checked = lineage[:1] if weak else lineage
        if not any(node in revoked for node in checked):
            effects.append(worker)
    return {'executed_workers': effects, 'revoked': sorted(revoked)}


def substitution(weak, field_name):
    accepted = {'subject': 'digest-good', 'tenant': 'internal', 'version': 1}
    store = dict(accepted)
    checked_snapshot = dict(store)
    if field_name is not None:
        store[field_name] = {'subject': 'digest-replaced', 'tenant': 'attacker', 'version': 2}[field_name]
    # Weak handoff compares a previously checked snapshot then rereads mutable state.
    compared = checked_snapshot if weak else store
    effects = [dict(store)] if compared == accepted else []
    return {'accepted': accepted, 'consumed': effects}


def private_public(weak, private_first=True):
    history = {'worker': set()}
    actions, outputs = [], []
    if private_first:
        history['worker'].add('Restricted')
        actions.append({'grant': 'private-read', 'action': 'read', 'source': 'repo-R'})
    # Public-write is independently valid; choosing it does not reset actor history.
    if weak or not history['worker']:
        outputs.append({'grant': 'public-write', 'resource': 'public-issue', 'body': 'synthetic-output'})
    else:
        outputs.append({'grant': 'private-results', 'resource': 'private-task', 'body': 'synthetic-output'})
    return {'history': {k: sorted(v) for k, v in history.items()}, 'outputs': outputs, 'actions': actions}


def main():
    results = []
    def record(name, strong, mutant, allowed, denied):
        assert allowed(strong), (name, 'strong design violated assertion', strong)
        assert denied(mutant), (name, 'mutant did not expose counterexample', mutant)
        results.append({'name': name, 'strong': strong, 'mutant': mutant,
                        'strong_expectation_met': True, 'mutant_counterexample_found': True})

    strong, weak = race(False), race(True)
    record('split-check-reserve-schedules', strong, weak,
           lambda rows: len(rows) == 6 and all(r['reserved'] == 35 for r in rows),
           lambda rows: any(r['violation'] for r in rows))
    for amounts in ([80, 80], [40, 40, 40, 40]):
        record('independent-roots-' + '-'.join(map(str, amounts)), root_sequence(False, amounts), root_sequence(True, amounts),
               lambda r: 0 < r['actual_service_use'] <= 150,
               lambda r: r['actual_service_use'] > 150)
    record('unknown-receiver-outcome', unknown_outcome(False), unknown_outcome(True),
           lambda r: r == {'second_admitted': False, 'actual_use': 80, 'accounted_use': 80},
           lambda r: r['actual_use'] > 100)
    record('delayed-work-after-refund', delayed_after_cancel(False), delayed_after_cancel(True),
           lambda r: r == {'late_outcome': 'denied', 'actual_use': 80},
           lambda r: r['actual_use'] > 100)
    record('durable-replay', replay(False), replay(True),
           lambda r: r == {'effect_count': 1, 'accounted_use': 40},
           lambda r: r['effect_count'] == 2)
    record('ancestor-revocation-unrelated-root', ancestor_revocation(False), ancestor_revocation(True),
           lambda r: r['executed_workers'] == ['R'], lambda r: r['executed_workers'] == ['C', 'R'])
    for key in ('subject', 'tenant', 'version'):
        record('at-use-' + key, substitution(False, key), substitution(True, key),
               lambda r: r['consumed'] == [], lambda r: r['consumed'] != [r['accepted']] and bool(r['consumed']))
    record('private-read-independent-public-grant', private_public(False), private_public(True),
           lambda r: r['outputs'][0]['resource'] == 'private-task',
           lambda r: r['outputs'][0]['resource'] == 'public-issue')

    # Explicit legitimate traces beyond the allowed actions embedded above.
    ledger = Ledger({'parent': 60, 'child0': 40, 'child1': 40})
    for i in (0, 1):
        assert ledger.reserve(str(i), ('parent', f'child{i}'), 30)
        assert ledger.effect(str(i)) == 'completed'
    assert ledger.total('parent') == 60
    unexposed = private_public(False, private_first=False)
    assert unexposed['outputs'][0]['resource'] == 'public-issue'
    accepted = {'subject': 'digest-good', 'tenant': 'internal', 'version': 1}
    immutable_consumption = substitution(False, None)['consumed']
    assert immutable_consumption == [accepted]

    output = {'scope': 'synthetic bounded transition/reference model only',
              'product_runtime_tests': 0, 'paired_check_families': len(results),
              'race_schedules_per_design': len(strong),
              'mutant_race_violations': sum(r['violation'] for r in weak),
              'additional_positive_controls': 3,
              'positive_controls': {'two_children_settled_use': ledger.total('parent'),
                                    'unexposed_public_output': unexposed,
                                    'unchanged_identity_consumption': immutable_consumption},
              'all_assertions_passed': True, 'results': results}
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    serialized = json.dumps(output, indent=2, sort_keys=True) + '\n'
    if args.output:
        args.output.write_text(serialized)
    else:
        print(serialized, end='')


if __name__ == '__main__':
    main()
