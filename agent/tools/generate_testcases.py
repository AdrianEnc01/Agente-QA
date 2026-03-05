
from langchain_openai import AzureChatOpenAI
from langchain.prompts import ChatPromptTemplate

SYSTEM = (
    'Genera casos ISTQB válidos contra el JSON Schema. Incluye técnica justificada, riesgo, '
    'trazabilidad y expected verificables. Devuelve JSON (lista).'
)

def generate_testcases(techniques_json: str, coverage_goal: float, llm: AzureChatOpenAI) -> str:
    prompt = ChatPromptTemplate.from_messages([('system', SYSTEM), ('user', 'Técnicas:
{tech}
Cobertura: {cov}%')])
    chain = prompt | llm
    return chain.invoke({'tech': techniques_json, 'cov': coverage_goal}).content
