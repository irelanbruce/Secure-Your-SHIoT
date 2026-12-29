#!/usr/bin/env python3
"""RB-001 offline CSV inventory quality checker. No network access."""
import argparse, csv, json
from collections import Counter
from pathlib import Path
FIELDS = ['asset_id','device_name','device_type','owner_alias','location_zone','network_segment','manufacturer','model','firmware_version','firmware_support_status','mfa_status','credential_status','remote_access','data_sensitivity','physical_safety_impact','internet_exposure','known_vulnerability','last_reviewed','evidence_reference','notes']
REQUIRED = ['asset_id','device_name','device_type']
REVIEW = ['owner_alias','firmware_support_status','mfa_status','credential_status','network_segment','internet_exposure']
UNKNOWN = {'','unknown','unverified','not assessed','n/a'}
def validate(path):
    errors=[]; review=[]; seen=Counter()
    with open(path, newline='', encoding='utf-8-sig') as f:
        reader=csv.DictReader(f)
        if reader.fieldnames != FIELDS:
            return {'status':'invalid_schema','records':0,'errors':['CSV header must match the 20-column template exactly.'],'needs_review':[]}
        count=0
        for line,row in enumerate(reader,start=2):
            count+=1
            if None in row or any(v is None for v in row.values()):
                errors.append(f'row {line}: malformed column count')
                continue
            asset=(row['asset_id'] or '').strip()
            if asset: seen[asset]+=1
            for key in REQUIRED:
                if (row[key] or '').strip().lower() in UNKNOWN:
                    errors.append(f'row {line}: missing required {key}')
            missing=[k for k in REVIEW if (row[k] or '').strip().lower() in UNKNOWN]
            if missing: review.append({'row':line,'asset_id':asset or '(missing)','fields':missing})
    for asset,n in seen.items():
        if n>1: errors.append(f'duplicate asset_id: {asset} ({n} rows)')
    if count==0: review.append({'row':None,'asset_id':'(empty inventory)','fields':['no devices entered']})
    return {'status':'errors' if errors else 'needs_review' if review else 'pass','records':count,'errors':errors,'needs_review':review}
def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('inventory',help='Path to private inventory CSV')
    ap.add_argument('--output',help='Optional private JSON report path')
    a=ap.parse_args()
    result=validate(a.inventory)
    payload=json.dumps(result,indent=2)
    if a.output: Path(a.output).write_text(payload+'\n',encoding='utf-8')
    print(payload)
    return 2 if result['errors'] else 0
if __name__=='__main__': raise SystemExit(main())
