
import os, base64, glob
import requests
import xml.etree.ElementTree as ET

ORG = os.getenv('ADO_ORG')
PROJECT = os.getenv('ADO_PROJECT')
PAT = os.getenv('ADO_PAT')
API_VER = '7.0'

BASE = f'https://dev.azure.com/{ORG}/{PROJECT}/_apis/wit/workitems/$Bug?api-version={API_VER}'
HEADERS = {'Content-Type': 'application/json-patch+json'}
if PAT:
    token = base64.b64encode(f':{PAT}'.encode()).decode()
    HEADERS['Authorization'] = f'Basic {token}'


def parse_surefire(glob_pattern: str):
    results = []
    for path in glob.glob(glob_pattern, recursive=True):
        tree = ET.parse(path); root = tree.getroot()
        for tc in root.findall('.//testcase'):
            failure = tc.find('failure'); error = tc.find('error')
            if failure is not None or error is not None:
                name = tc.attrib.get('name'); classname = tc.attrib.get('classname')
                node = failure or error
                results.append({
                    'title': f'QA Fail: {classname}.{name}',
                    'message': node.attrib.get('message',''),
                    'details': (node.text or '')
                })
    return results


def create_bug(title: str, description_html: str):
    if not (ORG and PROJECT and PAT):
        print('ADVERTENCIA: ADO_* no configurado.'); return None
    body = [
        {'op':'add','path':'/fields/System.Title','value': title},
        {'op':'add','path':'/fields/System.Tags','value':'ISTQB;Automation;Selenium'},
        {'op':'add','path':'/fields/Microsoft.VSTS.TCM.ReproSteps','value': description_html}
    ]
    resp = requests.post(BASE, headers=HEADERS, json=body, timeout=30)
    print('ADO response', resp.status_code)
    return resp


def create_bugs_from_surefire(glob_pattern: str):
    for f in parse_surefire(glob_pattern):
        html = (
            f"<p><b>Mensaje:</b> {f['message']}</p>"
            f"<pre>{f['details']}</pre>"
        )
        create_bug(f['title'], html)

if __name__ == '__main__':
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument('--from', dest='pattern', required=True)
    args = ap.parse_args()
    create_bugs_from_surefire(args.pattern)
