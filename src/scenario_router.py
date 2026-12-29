"""Secure Your SHIoT Phase 4: offline, deterministic triage prototype.
Advisory only. Never accesses a network, executes device actions, or claims AI inference.
"""
import argparse, json, re
from datetime import datetime, timezone
from pathlib import Path

RULES = (
    ("unknown_device", (r"unknown device",r"unrecognized device",r"unfamiliar device",r"new device on (?:my |the )?network"), ("RB-001","RB-005"), "Investigate ownership and inventory reconciliation."),
    ("camera_access", (r"camera.*(?:unknown login|unauthorized|stranger|suspicious|access)",r"(?:unknown login|unauthorized|stranger|suspicious).*camera",r"camera feed.*(?:shared|exposed)"), ("RB-006","RB-007"), "Review camera account access and preserve available logs."),
    ("unexpected_traffic", (r"(?:unexpected|unusual|suspicious).*traffic",r"(?:communicat|connect|send).*unknown (?:server|address|destination)",r"unexpected outbound",r"unusual network activity"), ("RB-005","RB-004"), "Review network logs and device inventory without assuming compromise."),
    ("garage_access", (r"garage.*(?:opened|unlocked|unauthorized|unexpected)",r"(?:unexpected|unauthorized).*garage"), ("RB-015",), "Confirm physical security and review access history."),
)

def assess(description):
    if not isinstance(description,str) or not description.strip():
        raise ValueError("A nonempty scenario description is required")
    if len(description)>4000: raise ValueError("Scenario exceeds 4000 characters")
    text=description.lower().strip()
    matched=[]
    for name,patterns,runbooks,action in RULES:
        if any(re.search(p,text) for p in patterns):
            matched.append({'category':name,'runbooks':list(runbooks),'review_question':action})
    runbooks=list(dict.fromkeys(rb for m in matched for rb in m['runbooks']))
    return {
        'input_description':description.strip(),
        'classification': [m['category'] for m in matched] or ['unclassified'],
        'recommended_runbooks':runbooks,
        'review_questions':[m['review_question'] for m in matched] or ['Request more detail and confirm the device, event, and available evidence.'],
        'human_review_required':True,
        'approval_status':'pending_human_review',
        'consequential_actions_permitted':False,
        'uncertainty':'No rule matched; do not infer a threat.' if not matched else 'Keyword matches are leads, not verified incident findings.',
        'evidence_status':'unverified_user_description',
        'engine':'deterministic_rules_v0.1',
        'ai_inference_used':False,
    }

def report(description):
    result=assess(description)
    return {'report_type':'synthetic_scenario_triage','generated_utc':datetime.now(timezone.utc).isoformat(),
            'assessment':result,'reviewer_name':None,'review_decision':None,
            'approved_action':None,'evidence_references':[],
            'disclaimer':'Educational decision support only. No live systems accessed or actions authorized.'}

def main():
    parser=argparse.ArgumentParser(description='Offline scenario-to-runbook routing, human review required')
    parser.add_argument('--scenario',required=True)
    parser.add_argument('--output',help='Optional JSON report path; use sanitized scenarios only')
    args=parser.parse_args()
    payload=json.dumps(report(args.scenario),indent=2)
    if args.output:Path(args.output).write_text(payload+'\n',encoding='utf-8')
    print(payload)
if __name__=='__main__':main()
