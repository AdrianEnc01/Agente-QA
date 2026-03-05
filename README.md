
# QA ISTQB Agent Starter (Python + LangChain · Java Selenium · Azure DevOps)

Este starter crea un **agente IA** que genera **casos de prueba alineados a ISTQB** y **automatizaciones** en **Selenium (Java + TestNG + POM)**, con pipeline para **Azure DevOps**.

## 🚀 Flujo
1. Ingesta de requisitos (historias/AC).
2. Derivación de técnicas ISTQB (EP, BVA, Decision Table, State Transition, Use Case).
3. Generación de casos (JSON Schema, trazabilidad, riesgo/prioridad).
4. Generación de código Selenium Java (Page Objects + TestNG).
5. Ejecución en Azure DevOps, reportes y creación de bugs.

## 📁 Estructura
```
qa-istqb-agent/
  agent/                # Agente (Python + LangChain)
  selenium/             # Automatización (Java + Maven + TestNG)
  reports/rtm/          # Matriz de trazabilidad generada
  azure-pipelines.yml   # Pipeline Azure DevOps
```

## ✅ Requisitos
- Python 3.11+
- Java 17 + Maven 3.9+
- Cuenta de **Azure OpenAI** (o OpenAI) para el LLM
- Azure DevOps (proyecto y PAT con permisos de Work Items)

## 🔐 Variables de entorno
```
AZURE_OPENAI_ENDPOINT=...
AZURE_OPENAI_API_KEY=...
AZURE_OPENAI_API_VERSION=2024-02-15-preview
AZURE_OPENAI_DEPLOYMENT=gpt-4o

ADO_ORG=tu-organizacion
ADO_PROJECT=tu-proyecto
ADO_PAT=xxxxxxx
```

## ▶️ Ejecutar localmente
```bash
cd agent
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python app.py

cd ../selenium
mvn -B test
```

## 🧪 Demo rápida sin LLM
Incluimos `requirements/login.txt` y un test de ejemplo para OrangeHRM.

## 📦 Pipeline en Azure DevOps
- Importa este repo
- Crea variables secretas `AZURE_OPENAI_*` y `ADO_PAT`
- Ejecuta `azure-pipelines.yml`
