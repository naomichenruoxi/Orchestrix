import os
import google.generativeai as genai
from langchain_google_genai import ChatGoogleGenerativeAI
from datetime import datetime
from .status_analysis import analyze_status

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPORTS_DIR = os.path.join(BASE_DIR, "..", "data", "status", "reports")

genai.configure(api_key=os.getenv("AIzaSyB1g9bm7hdz-HE6TGw6qmMpuf7BO0dsn5o"))

def generate_daily_report() -> str:
    tasks, diff = analyze_status()

    llm = ChatGoogleGenerativeAI(
        model="gemini-1.5-flash",
        temperature=0
    )

    prompt = f"""
    You are a Shadow Hardware Program Manager for a fictional hardware project.

    Your job is to generate a concise, Apple-style daily status update.

    TASK LIST:
    {tasks}

    CHANGES SINCE YESTERDAY:
    {diff}

    Write:
    - Overall program status
    - Top risks
    - Overdue items
    - Notable completions
    - Blocked tasks
    - Recommended follow-up actions

    Make it clean, readable, and professional.
    """

    summary = llm.invoke(prompt).content

    os.makedirs(REPORTS_DIR, exist_ok=True)
    today = datetime.now().strftime("%Y-%m-%d")
    path = os.path.join(REPORTS_DIR, f"{today}.md")

    with open(path, "w") as f:
        f.write(summary)

    return path
