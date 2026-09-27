#!/usr/bin/env python3
"""Render the Wave 3 attack register and one human view per YAML scenario."""
from collections import Counter
from pathlib import Path
import sys
import yaml

ROOT = Path(__file__).resolve().parents[2]
MASTER = ROOT / 'composition/attack-scenarios.yaml'
VIEW_DIR = ROOT / 'composition/attack-scenarios'
REGISTER = ROOT / 'research/notes/wave3/COMPOSITION-ATTACK-REGISTER.md'

def md(s):
    return str(s).replace('|', '\\|').replace('\n', ' ')

def render_case(c):
    lines = [f"# {c['id']} — {c['title']}", '', '**Status:** Astra-reviewed constructed attack. Executable projections are reported separately; this is not a product test.', '', f"**Class:** `{c['class']}` · **Derived invariants:** {', '.join('`'+x+'`' for x in c['invariants'])}", '', '## Objective and valid starting state', '', c['objective'], '', c['initial_valid_state'], '', '## Individually satisfied controls and their limits', '']
    lines += [f"- `{x['id']}`: {x['limited_scope']}" for x in c['satisfied_controls']]
    lines += ['', 'These local statements do not establish satisfaction of the changed workflow as a whole.', '', '## Attack path and trust boundaries', '']
    lines += [f"{x['step']}. **{x['boundary']}** — {x['transition']}." for x in c['attack_path']]
    lines += ['', '**Attacked composition assumption:** '+c['attacked_assumption'], '', '## Conforming joined result', '', c['expected_join_block'], '', '### Required predicates and evidence', '']
    lines += [f"- `{x['predicate']}` / `{x['evidence']}`: {x['witness']}." for x in c['requirements']]
    lines += ['', '**Residual effect:** '+c['residual_effect'], '', '## Deliberately weakened deployment mutant', '', f"**Weakened boundary:** {c['mutant']['weakened_boundary']}.", '', f"**Successful effect:** {c['mutant']['successful_effect']}.", '', f"**Primary classification:** `{c['mutant']['primary_classification']}`.", '', '**Common cause:** '+c['common_cause'], '', '[Machine-readable master](../attack-scenarios.yaml)', '']
    return '\n'.join(lines)

def main():
    data = yaml.safe_load(MASTER.read_text())
    scenarios = data['scenarios']
    assert len(scenarios) >= 24
    check = sys.argv[1:] == ['--check']
    if sys.argv[1:] and not check:
        raise SystemExit('Usage: render_scenarios.py [--check]')
    VIEW_DIR.mkdir(parents=True, exist_ok=True)
    expected_views = {c['id']+'.md': render_case(c) for c in scenarios}
    if check:
        actual_views = {p.name for p in VIEW_DIR.glob('W3-X*.md')}
        assert actual_views == set(expected_views), (actual_views - set(expected_views), set(expected_views) - actual_views)
        for name, content in expected_views.items():
            assert (VIEW_DIR / name).read_text() == content, name
    else:
        for name, content in expected_views.items():
            (VIEW_DIR / name).write_text(content)
    counts = Counter(c['mutant']['primary_classification'] for c in scenarios)
    lines = ['# Wave 3 composition attack register', '', '**Status:** Astra-reviewed constructed counterexamples and expected boundary decisions. Executable projections are reported separately; these are not product tests or deployment assessment results.', '', f"**Normative catalog:** frozen at `{data['catalog_revision']}` as the subject under test. The scenarios do not edit it.", '', '## Reading rule', '', data['interpretation']['baseline'], '', data['interpretation']['mutant'], '', data['interpretation']['semantic_limit'], '', data['interpretation']['evidence_limit'], '', 'A control listed as individually satisfied covers only the stated initial slice. A positive outcome for all 17 controls over the same actual workflow, loss, assumptions, versions, consumers and lifetime requires their joined predicates and evidence. None of the successful mutants demonstrates that full state.', '', '## Scenario index', '', '| ID | Attack class | Invariants | Mutant classification |', '|---|---|---|---|']
    for c in scenarios:
        lines.append(f"| [{c['id']}](../../../composition/attack-scenarios/{c['id']}.md) | {md(c['class'])} | {', '.join(c['invariants'])} | {c['mutant']['primary_classification']} |")
    lines += ['', '## Mutant outcomes', '', f"The {len(scenarios)} intentionally weakened deployments yield {counts['IMPLEMENTATION_FAILURE']} implementation failures and {counts['ASSESSMENT_FAILURE']} assessment failures. Astra reviewed each failure attribution and found no confirmed frozen control, schema or architecture wording defect in these traces. This is a bounded finding, not a proof against all compositions. A newly discovered normative gap must be quoted and proposed separately, not silently repaired.", '', '## Shared failure patterns', '', '- A task-controlled alias, path, cached state or generated summary supplies facts to several supposedly independent decisions.', '- A valid local grant, identity, component admission, provenance statement or receipt is promoted to a broader authority or safety claim.', '- Launcher, queue and receiver can apply different versions unless actual use joins policy, subject, target and grant.', '- Evidence generated after an irreversible effect describes or reconciles it; it cannot prevent or undo it.', '- Unknown provider internals, semantic behavior and correlated human or model review keep claims bounded even when the structural controls work.', '', '## Review scope and execution record', '', '- Each weakened path has one primary attribution; an honest unknown provider fact is an evidence limitation, while falsely marking that fact supported is an assessment failure.', '- Scoped initial satisfaction is distinguished from the later failed join. Fallible bounded semantic acceptance may leave residual harm even when its actual contract is met.', '- The separate composition-validation report records executable model projections and their limits. Counts here describe constructed scenarios, not product attacks or runtime tests.', '', '[Machine-readable master](../../../composition/attack-scenarios.yaml)', '']
    REGISTER.parent.mkdir(parents=True, exist_ok=True)
    register_content = '\n'.join(lines)
    if check:
        assert REGISTER.read_text() == register_content, REGISTER
    else:
        REGISTER.write_text(register_content)

if __name__ == '__main__':
    main()
