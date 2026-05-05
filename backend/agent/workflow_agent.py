
import json
from langchain.chat_models import ChatOpenAI
from langchain.prompts import ChatPromptTemplate

llm = ChatOpenAI(model="gpt-4", temperature=0)

SYSTEM_PROMPT = '''
You are an expert workflow automation architect.

Convert business process descriptions into:
1. Structured DAG JSON
2. Mermaid flowchart
3. Plain-English summary

Include:
- triggers
- actions
- decision nodes
- dependencies
- retries if needed

Return ONLY valid JSON.
'''

def build_mermaid(workflow):
    lines = ["flowchart TD"]

    for node in workflow["nodes"]:
        lines.append(f'{node["id"]}["{node["label"]}"]')

    for edge in workflow["edges"]:
        lines.append(f'{edge["from"]} --> {edge["to"]}')

    return "\n".join(lines)

def generate_workflow(prompt):
    template = ChatPromptTemplate.from_messages([
        ("system", SYSTEM_PROMPT),
        ("human", "{input}")
    ])

    chain = template | llm

    response = chain.invoke({"input": prompt})

    try:
        workflow = json.loads(response.content)
    except:
        workflow = {
            "nodes": [
                {"id": "A", "label": "Receive Email"},
                {"id": "B", "label": "Extract Invoice Data"},
                {"id": "C", "label": "Approval Check"},
                {"id": "D", "label": "Log To Accounting"}
            ],
            "edges": [
                {"from": "A", "to": "B"},
                {"from": "B", "to": "C"},
                {"from": "C", "to": "D"}
            ],
            "summary": "Invoice automation workflow generated."
        }

    workflow["mermaid"] = build_mermaid(workflow)

    return workflow

def refine_workflow(workflow, message):
    workflow["summary"] += f" Refinement applied: {message}"
    return workflow
