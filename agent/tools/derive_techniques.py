
from langchain_openai import AzureChatOpenAI
from langchain.prompts import ChatPromptTemplate

SYSTEM = (
    'Eres experto ISTQB. Dado el test basis, extrae variables y deriva EP, BVA, Decision Table, '
    'State Transition y Use Case. Entrega JSON con: ep, bva, decision_table, state, use_cases.'
)

def derive_techniques(requirements_text: str, llm: AzureChatOpenAI) -> str:
    prompt = ChatPromptTemplate.from_messages([('system', SYSTEM), ('user', '{reqs}')])
    chain = prompt | llm
    return chain.invoke({'reqs': requirements_text}).content
