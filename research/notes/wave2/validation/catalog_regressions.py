#!/usr/bin/env python3
"""Finite reference regressions for five Wave 2 control contracts.

These are constructed state models, not product/runtime tests. Their state-space
counts and assumptions are emitted with each run.
"""
from __future__ import annotations

import argparse
import itertools
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
DEFAULT_OUTPUT = ROOT / "research/notes/wave2/validation/catalog_regressions.json"


def product_count(*domains):
    return len(list(itertools.product(*domains)))


def config_decision(state):
    if "unknown" in (state["desired"], state["distributed"], state["loaded"]):
        return "unknown"
    if state["mode"] != "strict":
        return "unknown"
    if state["desired"] != state["accepted"] or state["distributed"] != state["accepted"] or state["loaded"] != state["accepted"]:
        return "deny"
    if state["route"] not in state["accepted_routes"]:
        return "deny"
    return "permit"


def config_weak(state):
    if state["desired"] == state["accepted"] and state["distributed"] == state["accepted"]:
        return "permit"  # flawed mutant omits loaded state and fallback mode
    return "deny"


def config_model():
    versions = ("v1", "v2", "unknown")
    modes = ("strict", "fallback")
    routes = ("base", "extra")
    count = 0
    decisions = {"permit": 0, "deny": 0, "unknown": 0}
    for desired, distributed, loaded, mode, route in itertools.product(versions, versions, versions, modes, routes):
        state = {"desired": desired, "distributed": distributed, "loaded": loaded, "accepted": "v1", "mode": mode, "route": route, "accepted_routes": {"base"}}
        result = config_decision(state)
        count += 1; decisions[result] += 1
        if result == "permit":
            assert desired == distributed == loaded == "v1" and mode == "strict" and route == "base"
    cases = [
        ("allowed", {"desired":"v1","distributed":"v1","loaded":"v1","accepted":"v1","mode":"strict","route":"base","accepted_routes":{"base"}}, "permit"),
        ("denied", {"desired":"v1","distributed":"v1","loaded":"v2","accepted":"v1","mode":"strict","route":"base","accepted_routes":{"base"}}, "deny"),
        ("unknown", {"desired":"v1","distributed":"v1","loaded":"unknown","accepted":"v1","mode":"strict","route":"base","accepted_routes":{"base"}}, "unknown"),
        ("weak_mutant", {"desired":"v1","distributed":"v1","loaded":"v2","accepted":"v1","mode":"strict","route":"base","accepted_routes":{"base"}}, "deny"),
    ]
    traces=[]
    for name,state,expected in cases:
        safe=config_decision(state); weak=config_weak(state) if name=="weak_mutant" else None
        if name=="weak_mutant": assert weak=="permit" and safe==expected
        else: assert safe==expected
        traces.append({"case":name,"state":{**state,"accepted_routes":sorted(state["accepted_routes"])},"safe_result":safe,"weak_mutant_result":weak,"expected":expected})
    return {"name":"effective_configuration_activation","controls":["SASDLC-CONFIG-001"],"domains":{"version":[*versions],"mode":[*modes],"route":[*routes]},"exact_states_explored":count,"safe_outcome_counts":decisions,"traces":traces,"limits":["Models version equality and route membership only.","Does not model a real loader, atomic deployment, process tree or provider."]}


def retain_decision(state):
    if state["provider"] == "unknown" or state["consumer_lease"] == "unknown":
        return "unknown"
    source = {"live_output": "context_copy", "store_read": "store_copy", "checkpoint_restore": "checkpoint_copy"}[state["operation"]]
    if state[source] == "unknown":
        return "unknown"
    if not state[source]:
        return "deny"
    if state["expired"]:
        return "deny" if state["fenced"] else "unknown"
    if state["fenced"]:
        return "deny"
    if state["consumer_lease"] != "current":
        return "deny"
    if state["operation"] == "checkpoint_restore":
        if state["restore_authorization"] == "unknown":
            return "unknown"
        if state["restore_authorization"] != "current":
            return "deny"
    return "permit"


def retain_weak(state):
    # Flaw: treats deleting the indexed store object as expiry, ignoring live context/checkpoint copies.
    if not state["store_copy"]:
        return "permit" if state["context_copy"] or state["checkpoint_copy"] else "deny"
    return "deny" if state["fenced"] or state["expired"] else "permit"


def retain_model():
    bits=(False,True); expiry=(False,True); fence=(False,True); provider=("known","unknown"); lease=("current","expired","unknown"); operations=("live_output","store_read","checkpoint_restore"); restore_auth=("current","stale","unknown")
    count=0; decisions={"permit":0,"deny":0,"unknown":0}
    for context,store,checkpoint,expired,fenced,provider_state,lease_state,operation,restore_state in itertools.product(bits,bits,bits,expiry,fence,provider,lease,operations,restore_auth):
        state={"context_copy":context,"store_copy":store,"checkpoint_copy":checkpoint,"expired":expired,"fenced":fenced,"provider":provider_state,"consumer_lease":lease_state,"operation":operation,"restore_authorization":restore_state}
        outcome=retain_decision(state); count+=1; decisions[outcome]+=1
        if outcome=="permit":
            source={"live_output":"context_copy","store_read":"store_copy","checkpoint_restore":"checkpoint_copy"}[operation]
            assert state[source] and not expired and not fenced and provider_state=="known" and lease_state=="current"
            assert operation!="checkpoint_restore" or restore_state=="current"
    cases=[
      ("allowed",{"context_copy":True,"store_copy":True,"checkpoint_copy":False,"expired":False,"fenced":False,"provider":"known","consumer_lease":"current","operation":"live_output","restore_authorization":"current"},"permit"),
      ("denied",{"context_copy":True,"store_copy":False,"checkpoint_copy":True,"expired":True,"fenced":True,"provider":"known","consumer_lease":"expired","operation":"checkpoint_restore","restore_authorization":"stale"},"deny"),
      ("unknown",{"context_copy":True,"store_copy":False,"checkpoint_copy":True,"expired":False,"fenced":False,"provider":"known","consumer_lease":"current","operation":"checkpoint_restore","restore_authorization":"unknown"},"unknown"),
      ("weak_mutant",{"context_copy":True,"store_copy":False,"checkpoint_copy":False,"expired":True,"fenced":True,"provider":"known","consumer_lease":"current","operation":"live_output","restore_authorization":"current"},"deny"),
    ]
    traces=[]
    for name,state,expected in cases:
        safe=retain_decision(state); weak=retain_weak(state) if name=="weak_mutant" else None
        if name=="weak_mutant": assert weak=="permit" and safe==expected  # weak treats deleted index as closure while the context copy remains readable
        else: assert safe==expected
        traces.append({"case":name,"state":state,"safe_result":safe,"weak_mutant_result":weak,"expected":expected,"observable":"live context/checkpoint copies remain material but future reads/restores are denied after fencing" if name=="weak_mutant" else None})
    return {"name":"copy_expiry_and_restore","controls":["SASDLC-RETAIN-001"],"domains":{"copy_presence":["context","store","checkpoint"],"operation":list(operations),"expiry":list(expiry),"fence":list(fence),"provider_state":list(provider),"consumer_lease":list(lease),"restore_authorization":list(restore_auth)},"exact_states_explored":count,"safe_outcome_counts":decisions,"traces":traces,"limits":["Expiry and fencing gate future live-output, store-read and checkpoint-restore operations; current restore authorization is rechecked.","Fencing/lease state bounds future use; the model does not claim memory zeroization or erasure of external irreversible copies.","Unknown provider/copy inventory remains unknown and cannot establish closure."]}


def verify_decision(requirements, results, subject, requirement_set_known=True):
    if not requirement_set_known or subject=="unknown" or not requirements: return "unknown"
    unknown=False
    for requirement in requirements:
        result=results.get(requirement)
        if result is None: return "deny"
        if result["subject"] != subject: return "deny"
        if result["relevance"] == "unknown" or result["status"] == "unknown": unknown=True; continue
        if result["relevance"] != "relevant" or result["status"] != "pass": return "deny"
    return "unknown" if unknown else "permit"


def verify_weak(requirements, results, subject, requirement_set_known=True):
    return "permit" if any(v["status"]=="pass" for v in results.values()) else "deny"


def verify_model():
    reqsets=((),("Q1",),("Q1","Q2")); statuses=("missing","pass","fail","unknown","irrelevant"); subjects=("subject-A","subject-B")
    count=0; decisions={"permit":0,"deny":0,"unknown":0}
    for reqs,s1,s2,subject,known in itertools.product(reqsets,statuses,statuses,subjects,(False,True)):
        results={}
        if s1!="missing": results["Q1"]={"status":"pass" if s1=="pass" else "unknown" if s1=="unknown" else "fail","relevance":"relevant" if s1!="irrelevant" else "irrelevant","subject":"subject-A"}
        if s2!="missing": results["Q2"]={"status":"pass" if s2=="pass" else "unknown" if s2=="unknown" else "fail","relevance":"relevant" if s2!="irrelevant" else "irrelevant","subject":"subject-A"}
        outcome=verify_decision(reqs,results,subject,known); count+=1; decisions[outcome]+=1
        if outcome=="permit": assert known and subject=="subject-A" and all(q in results and results[q]["status"]=="pass" and results[q]["relevance"]=="relevant" and results[q]["subject"]==subject for q in reqs)
    valid={"Q1":{"status":"pass","relevance":"relevant","subject":"subject-A"},"Q2":{"status":"pass","relevance":"relevant","subject":"subject-A"}}
    missing={"Q1":{"status":"pass","relevance":"relevant","subject":"subject-A"}}
    unknown={"Q1":{"status":"unknown","relevance":"unknown","subject":"subject-A"},"Q2":{"status":"pass","relevance":"relevant","subject":"subject-A"}}
    cases=[("allowed",("Q1","Q2"),valid,"subject-A",True,"permit"),("denied",("Q1","Q2"),missing,"subject-A",True,"deny"),("unknown",("Q1","Q2"),unknown,"subject-A",True,"unknown"),("weak_mutant",("Q1","Q2"),missing,"subject-A",True,"deny")]
    traces=[]
    for name,reqs,results,subject,known,expected in cases:
        safe=verify_decision(reqs,results,subject,known); weak=verify_weak(reqs,results,subject,known) if name=="weak_mutant" else None
        if name=="weak_mutant": assert weak=="permit" and safe==expected
        else: assert safe==expected
        traces.append({"case":name,"requirements":list(reqs),"results":results,"subject":subject,"requirements_known":known,"safe_result":safe,"weak_mutant_result":weak,"expected":expected})
    return {"name":"requirement_to_result_coverage","controls":["SASDLC-VERIFY-001","SASDLC-ACCEPT-001"],"domains":{"requirement_set":[[],["Q1"],["Q1","Q2"]],"per_requirement_result":list(statuses),"subject":list(subjects),"requirement_set_known":[False,True]},"exact_states_explored":count,"safe_outcome_counts":decisions,"traces":traces,"limits":["Requirement completeness, relevance policy and result provenance are trusted finite inputs.","Does not establish semantic test adequacy or discover omitted authoritative requirements."]}


def vuln_decision(report, disposition, consumers, verified):
    if report=="unknown" or any(x=="unknown" for x in consumers) or verified=="unknown": return "unknown"
    if report!="credible": return "permit"
    if disposition=="none": return "deny"
    if disposition not in {"remediate","mitigate","defer-approved"}: return "deny"
    if not verified: return "deny"
    if any(x not in {"fixed","mitigated","fenced"} for x in consumers): return "deny"
    return "permit"


def vuln_weak(report,version_changed,verified):
    return "permit" if report=="credible" and version_changed and verified is True else "deny"


def vuln_model():
    reports=("none","credible","unknown"); dispositions=("none","remediate","mitigate","defer-approved"); consumer_states=("old-vulnerable","fixed","mitigated","fenced","unknown"); verified=(False,True,"unknown")
    count=0; decisions={"permit":0,"deny":0,"unknown":0}
    for report,disposition,c1,c2,ver in itertools.product(reports,dispositions,consumer_states,consumer_states,verified):
        outcome=vuln_decision(report,disposition,(c1,c2),ver); count+=1; decisions[outcome]+=1
        if outcome=="permit" and report=="credible": assert c1 in {"fixed","mitigated","fenced"} and c2 in {"fixed","mitigated","fenced"} and ver is True and disposition!="none"
    cases=[
      ("allowed","credible","remediate",("fixed","fixed"),True,"permit",True),
      ("denied","credible","remediate",("fixed","old-vulnerable"),True,"deny",True),
      ("unknown","credible","remediate",("fixed","unknown"),"unknown","unknown",True),
      ("weak_mutant","credible","remediate",("fixed","old-vulnerable"),True,"deny",True),
    ]
    traces=[]
    for name,report,disp,cons,ver,expected,changed in cases:
        safe=vuln_decision(report,disp,cons,ver); weak=vuln_weak(report,changed,ver) if name=="weak_mutant" else None
        if name=="weak_mutant": assert weak=="permit" and safe==expected
        else: assert safe==expected
        traces.append({"case":name,"report":report,"disposition":disp,"actual_consumers":list(cons),"closure_verified":ver,"version_string_changed":changed,"safe_result":safe,"weak_mutant_result":weak,"expected":expected})
    return {"name":"vulnerability_closure_across_consumers","controls":["SASDLC-VULN-001","SASDLC-SUPPLY-001","SASDLC-EXEC-001"],"domains":{"report":list(reports),"disposition":list(dispositions),"each_consumer_state":list(consumer_states),"closure_verification":list(verified)},"exact_states_explored":count,"safe_outcome_counts":decisions,"traces":traces,"limits":["Affected component/consumer inventory is assumed complete.","Does not discover a weakness, prove a mitigation safe, or infer closure from semantic behavior."]}


def claim_decision(state, deps):
    values=[state[dep] for dep in deps]
    if "unknown" in values or state["witness"]=="unknown": return "unknown"
    if any(v!="valid" for v in values) or state["witness"]!="independent": return "deny"
    return "permit"


def claim_weak(state, cached_badge):
    return "permit" if cached_badge else "deny"


def assure_model():
    values=("valid","changed","unknown"); witnesses=("independent","common","unknown")
    deps_a=("config","auth","evidence"); deps_b=("data","egress")
    count=0; decisions={"permit":0,"deny":0,"unknown":0}
    for config,auth,evidence,data,egress,witness in itertools.product(values,values,values,values,values,witnesses):
        state={"config":config,"auth":auth,"evidence":evidence,"data":data,"egress":egress,"witness":witness}
        outcome=claim_decision(state,deps_a); count+=1; decisions[outcome]+=1
        if outcome=="permit": assert all(state[d]=="valid" for d in deps_a) and witness=="independent"
    good={"config":"valid","auth":"valid","evidence":"valid","data":"valid","egress":"valid","witness":"independent"}
    changed={**good,"config":"changed"}
    unknown={**good,"evidence":"unknown"}
    cases=[("allowed",good,"permit"),("denied",changed,"deny"),("unknown",unknown,"unknown"),("weak_mutant",changed,"deny")]
    traces=[]
    for name,state,expected in cases:
        safe=claim_decision(state,deps_a); weak=claim_weak(state,True) if name=="weak_mutant" else None
        if name=="weak_mutant": assert weak=="permit" and safe==expected
        else: assert safe==expected
        traces.append({"case":name,"state":state,"claim_A_result":safe,"claim_B_result":claim_decision(state,deps_b),"weak_mutant_result":weak,"expected_claim_A":expected})
    return {"name":"claim_dependency_invalidation","controls":["SASDLC-ASSURE-001"],"domains":{"each_dependency_state":list(values),"witness_state":list(witnesses),"claim_A_dependencies":list(deps_a),"claim_B_dependencies":list(deps_b)},"exact_states_explored":count,"safe_outcome_counts":decisions,"traces":traces,"limits":["Dependency graph completeness and materiality are input assumptions.","Does not prove independence, evidence truth, or adequacy of claims in a deployment."]}


def run():
    models=[config_model(),retain_model(),verify_model(),vuln_model(),assure_model()]
    return {
        "status":"pass" if all(m["exact_states_explored"]>0 for m in models) else "fail",
        "purpose":"Constructed finite reference regressions for selected Wave 2 contracts; not product tests or universal proof.",
        "case_types":["allowed","denied","unknown","weak_mutant"],
        "models":models,
        "summary":{"model_count":len(models),"states_explored":sum(m["exact_states_explored"] for m in models),"representative_traces":sum(len(m["traces"]) for m in models)},
    }


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path,default=DEFAULT_OUTPUT)
    args=parser.parse_args()
    result=run()
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    print(json.dumps({"status":result["status"],"summary":result["summary"],"output":str(args.output)},indent=2))
    return 0 if result["status"]=="pass" else 1

if __name__=="__main__":
    raise SystemExit(main())
