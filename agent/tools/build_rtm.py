
import json, csv, os

def build_rtm_csv(testcases_path: str, out_csv: str):
    os.makedirs(os.path.dirname(out_csv), exist_ok=True)
    with open(testcases_path, 'r', encoding='utf-8') as f:
        tcs = json.load(f)
    by_req = {}
    for tc in tcs:
        for req in tc.get('traceability',{}).get('requirements', []):
            by_req.setdefault(req, []).append(tc.get('id'))
    rows = []
    for req, ids in sorted(by_req.items()):
        rows.append({'requirement_id': req, 'test_case_ids': ';'.join(ids), 'count': len(ids)})
    with open(out_csv, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=['requirement_id','test_case_ids','count'])
        w.writeheader(); w.writerows(rows)
