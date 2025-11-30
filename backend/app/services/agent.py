# import os
# import google.generativeai as genai
# from langchain_google_genai import ChatGoogleGenerativeAI
# from langchain.agents import initialize_agent, AgentType

# from .tools import (
#     search_docs_tool,
#     task_query_tool,
#     component_query_tool
# )

# genai.configure(api_key=os.getenv("AIzaSyB1g9bm7hdz-HE6TGw6qmMpuf7BO0dsn5oY"))

# llm = ChatGoogleGenerativeAI(
#     model="gemini-1.5-flash",
#     temperature=0,
# )

# tools = [
#     search_docs_tool,
#     task_query_tool,
#     component_query_tool
# ]

# agent = initialize_agent(
#     tools=tools,
#     llm=llm,
#     agent=AgentType.OPENAI_FUNCTIONS,   # still works with Gemini
#     verbose=True
# )

async def ask_shadow_epm(question: str) -> str:
    return agent.run(question)

from langchain_google_genai import ChatGoogleGenerativeAI
import os

model = ChatGoogleGenerativeAI(
    model="gemini-pro",
    google_api_key=os.getenv("AIzaSyB1g9bm7hdz-HE6TGw6qmMpuf7BO0dsn5o")
)

def ask_shadow_epm(prompt: str):
    response = model.invoke(prompt)
    return response.content if hasattr(response, "content") else response

