
import os

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()


def review_answer(question, resume_context, answer):

    llm = ChatGoogleGenerativeAI(
        model="gemini-3.5-flash-lite",
        google_api_key=os.getenv("GOOGLE_API_KEY"),
        temperature=0
    )

    prompt = f"""
You are a strict reviewer for an AI Resume Analyzer.

Review the answer using only the retrieved resume information.

USER QUESTION:
{question}

RETRIEVED RESUME INFORMATION:
{resume_context}

GENERATED ANSWER:
{answer}

Check the following:

1. Is every factual claim supported by the resume?
2. Did the answer invent any skills or experience?
3. Does the answer correctly identify missing information?
4. Does the answer actually answer the user's question?

If the answer is accurate and grounded, return it unchanged.

If the answer contains unsupported claims, correct it
using only the retrieved resume information.

Never invent information.

Return only the reviewed final answer.
"""

    response = llm.invoke(prompt)

    return response.text
