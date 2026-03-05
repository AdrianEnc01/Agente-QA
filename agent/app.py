
import os, json, re
from pathlib import Path
from langchain_openai import AzureChatOpenAI
from core.validators.schema_validator import validate_testcases
from tools.derive_techniques import derive_techniques
from tools.generate_testcases import generate_testcases
from tools.build_rtm import build_rtm_csv
from tools.generate_selenium_java import write_java_project, write_tests_from_cases

ROOT = Path(__file__).resolve().parents[1]
REQ_PATH = ROOT / 'requirements' / 'login.txt'
SCHEMA_PATH = ROOT / 'agent' / 'core' / 'schema' / 'test_case_schema.json'
OUT_DIR = ROOT / 'generated'

def get_llm():
    return AzureChatOpenAI(
        azure_deployment=os.getenv('AZURE_OPENAI_DEPLOYMENT','gpt-4o'),
        api_key=os.getenv('AZURE_OPENAI_API_KEY'),
        azure_endpoint=os.getenv('AZURE_OPENAI_ENDPOINT'),
        api_version=os.getenv('AZURE_OPENAI_API_VERSION','2024-02-15-preview')
    )

def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    requirements_text = REQ_PATH.read_text(encoding='utf-8')
    llm = get_llm()
    print('>> Derivando técnicas ISTQB...')
    techniques = derive_techniques(requirements_text, llm)
    print('>> Generando casos de prueba...')
    raw_cases = generate_testcases(techniques, 90.0, llm)
    try:
        testcases = json.loads(raw_cases)
    except json.JSONDecodeError:
        m = re.search(r'\[.*\]', raw_cases, re.S)
        if not m: raise
        testcases = json.loads(m.group(0))
    validate_testcases(testcases, str(SCHEMA_PATH))
    (OUT_DIR / 'testcases.json').write_text(json.dumps(testcases, indent=2, ensure_ascii=False), encoding='utf-8')
    print('>> Generando proyecto Java Selenium...')
    write_java_project('selenium')
    write_tests_from_cases(testcases, project_root='selenium')
    print('>> Construyendo RTM...')
    build_rtm_csv(str(OUT_DIR / 'testcases.json'), 'reports/rtm/rtm.csv')
    print('OK. Casos en generated/testcases.json, código en selenium/, RTM en reports/rtm/rtm.csv')

if __name__ == '__main__':
    main()
