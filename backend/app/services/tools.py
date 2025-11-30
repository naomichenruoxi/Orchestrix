import os
import json
from langchain.tools import Tool
from .rag import get_retriever

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TASKS_PATH = os.path.join(BASE_DIR, "..", "data", "tasks", "tasks.json")
COMPONENTS_PATH = os.path.join(BASE_DIR, "..", "data", "tasks", "components.json")

with open(TASKS_PATH) as f:
    TASKS = json.load(f)

with open(COMPONENTS_PATH) as f:
    COMPONENTS = json.load(f)

# ---------------------------
# RAG Search Tool
# ---------------------------
def search_docs(query: str) -> str:
    retriever = get_retriever()
    docs = retriever.get_relevant_documents(query)
    return "\n\n".join(d.page_content for d in docs)

search_docs_tool = Tool(
    name="search_docs",
    func=search_docs,
    description="Search project documentation for info about specs, tests, risks, and schedule."
)

# ---------------------------
# Task Lookup Tool
# ---------------------------
def query_task(task_id: str) -> str:
    for t in TASKS:
        if t["id"] == task_id:
            return json.dumps(t, indent=2)
    return f"Task {task_id} not found."

task_query_tool = Tool(
    name="query_task",
    func=query_task,
    description="Lookup tasks by ID including status, due date, and dependencies."
)

# ---------------------------
# Component Lookup Tool
# ---------------------------
def query_component(component_id: str) -> str:
    for c in COMPONENTS:
        if c["id"] == component_id:
            return json.dumps(c, indent=2)
    return f"Component {component_id} not found."

component_query_tool = Tool(
    name="query_component",
    func=query_component,
    description="Lookup hardware components and dependency structure."
)
