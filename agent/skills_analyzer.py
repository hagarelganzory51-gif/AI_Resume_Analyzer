
import os

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()


def analyze_skills(vector_store):


    
    documents = vector_store.similarity_search(
        "programming languages frameworks libraries tools technologies technical skills",
        k=10
    )


   
    context = "\n\n".join(
        document.page_content for document in documents
    )

    if not context.strip():
        return "No skills information found in the resume."


    
    llm = ChatGoogleGenerativeAI(
        model="gemini-3.5-flash-lite",
        google_api_key=os.getenv("GOOGLE_API_KEY")
    )


   
    prompt = f"""
You are an expert technical resume analyzer.

Analyze the resume information carefully.

Extract ALL skills explicitly mentioned in the provided text.

Organize them into these categories:

1. Programming Languages
2. Frameworks and Libraries
3. Tools and Technologies
4. Other Technical Skills

Important rules:
- Include every skill mentioned in the context.
- Do not ignore skills just because they appear in a short sentence.
- Do not invent skills.
- Do not add a skill unless it is explicitly mentioned.
- If a category has no information, write "Not mentioned".
- Avoid repeating the same skill.

Resume Information:
{context}

Skills Analysis:
"""


   
    response = llm.invoke(prompt)

    return response.text
