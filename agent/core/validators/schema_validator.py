
import json
from jsonschema import validate

def validate_testcases(testcases: list, schema_path: str):
    with open(schema_path, 'r', encoding='utf-8') as f:
        schema = json.load(f)
    for tc in testcases:
        validate(instance=tc, schema=schema)
