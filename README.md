# Orchestrix
An MCP that reads all the docs/tasks for a hardware project, keeps a mental model of components &amp; milestones, and can answer questions / surface risks like a project / product manager.
<<<<<<< HEAD

# 🧩 MCP‑Style Architecture
Although Orchestrix runs as a standard FastAPI microservice, its internal design follows the MCP (Model Context Protocol) pattern used by advanced agentic systems.

This gives Orchestrix:

Tool calling

Structured environment

Deterministic agent behavior

Separation of unstructured + structured reasoning

Automatic scheduled actions

# 🔧 1. Tools (MCP Tooling Model)
In MCP, the agent never directly acts on the world — it calls tools exposed by the host environment.

Orchestrix implements this pattern in:

backend/app/services/tools.py
We define MCP‑style tool functions:

search_docs → RAG / doc retrieval

query_task → structured task lookup

query_component → component dependency graph lookup

Each tool:

has a name

has a Python function

has a description

is passed into the agent in agent.py

This mirrors MCP JSON tools exactly, but implemented inside Python + LangChain.

# 🧠 2. Agent With Tool‑Calling
The intelligent “Shadow PM” agent is:

backend/app/services/agent.py
We initialize a Gemini LLM inside a LangChain tool‑calling agent:

LLM decides when to call each tool

The agent automatically:

retrieves docs

looks up components

queries blocked tasks

Combines unstructured + structured data

Produces grounded, correct responses

This is identical to MCP’s “automated routing between tools + LLM” design.

# 📚 3. RAG = MCP Context Provider
MCP emphasizes that the model does not store task context internally — context is loaded dynamically.

Our implementation mirrors this:

All docs in data/docs/

Chunked + embedded with Gemini (rag.py)

Stored in ChromaDB

Pulled dynamically at inference time

This gives the agent a context window far beyond the LLM’s native limit — exactly the purpose of MCP.

# 🗂 4. Memory = Snapshot System
MCP encourages agents to store state outside the model, not inside the prompt.

We implemented that via:

backend/app/services/status_analysis.py
backend/data/status/last_snapshot.json
This creates a persistent form of MCP episodic memory:

Yesterday’s task snapshot

Today’s task list

Compute diff (“memory” of what changed)

This mirrors MCP’s external state management.

# ⏰ 5. Scheduled Actions = MCP Background Tasks
MCP supports background workers.

We implemented:

backend/app/core/scheduler.py
Which:

runs daily

reads task diffs

generates status report automatically

This is exactly how MCP daemons perform timed actions (e.g., refreshing data sources).

# 📡 6. Exposed API = MCP Server Interface
While not using MCP wire format, your FastAPI backend gives the same capabilities:

/v1/ask → agent inference API

/v1/run-daily → background job trigger

This makes Orchestrix deployable as a service that other MCP frameworks could call.
=======
>>>>>>> origin/roxy-clean
