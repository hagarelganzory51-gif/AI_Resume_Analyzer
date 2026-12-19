
import os

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()


def route_question(question):

    llm = ChatGoogleGenerativeAI(
        model="gemini-3.5-flash-lite",
        google_api_key=os.getenv("GOOGLE_API_KEY"),
        temperature=0
    )

    prompt = f"""
You are a routing system for an AI Resume Analyzer.

Choose the best route for the user's question.

Available routes:

1. skills:
Questions about programming languages, frameworks,
libraries, tools, and technical skills.

2. job_match:
Questions about comparing a resume with a job description,
matching requirements, or missing qualifications.

3. resume_qa:
General questions about the candidate's resume,
projects, education, or experience.

USER QUESTION:
{question}

Return ONLY one of these exact values:
skills
job_match
resume_qa
"""

    response = llm.invoke(prompt)

    route = response.text.strip().lower()

    if route not in ["skills", "job_match", "resume_qa"]:
        return "resume_qa"

    return route
