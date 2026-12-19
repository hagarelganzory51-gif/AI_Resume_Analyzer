
import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()


def answer_question(vector_store, question):


   
    documents = vector_store.similarity_search(
        question,
        k=3
    )


   
    context = "\n\n".join(
        document.page_content for document in documents
    )


    
    llm = ChatGoogleGenerativeAI(
        model="gemini-3.5-flash-lite",
        google_api_key=os.getenv("GOOGLE_API_KEY")
    )


    
    prompt = f"""
    You are an AI Resume Analyzer.

    Answer the question using only the information
    provided in the resume context.

    If the answer is not available in the context,
    say that the information is not mentioned in the resume.

    Resume Context:
    {context}

    Question:
    {question}

    Answer:
    """


    
    response = llm.invoke(prompt)

    return response.text
