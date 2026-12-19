
import os

from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI

from langchain_core.prompts import (
    ChatPromptTemplate,
    MessagesPlaceholder
)

from langchain_core.chat_history import InMemoryChatMessageHistory

from langchain_core.runnables.history import RunnableWithMessageHistory

from langchain_core.output_parsers import StrOutputParser


load_dotenv()




session_histories = {}


def get_session_history(session_id):

    if session_id not in session_histories:
        session_histories[session_id] = InMemoryChatMessageHistory()

    return session_histories[session_id]


def create_conversation_chain(vector_store):


    
    llm = ChatGoogleGenerativeAI(
        model="gemini-3.5-flash-lite",
        google_api_key=os.getenv("GOOGLE_API_KEY")
    )


    
    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            "You are an AI Resume Analyzer. "
            "Answer questions clearly and accurately. "
            "Use the retrieved resume information as your main source. "
            "Use previous conversation history to understand "
            "follow-up questions. "
            "Never invent skills, qualifications, or experience. "
            "If information is missing from the resume, say so.\n\n"
            "RETRIEVED RESUME INFORMATION:\n{context}"
        ),

        MessagesPlaceholder(variable_name="history"),

        ("human", "{question}")
    ])


  
    chain = prompt | llm | StrOutputParser()


   
    conversation_chain = RunnableWithMessageHistory(
        chain,
        get_session_history,
        input_messages_key="question",
        history_messages_key="history"
    )

    return conversation_chain


def chat_with_resume(
    conversation_chain,
    vector_store,
    question,
    session_id
):


   
    documents = vector_store.similarity_search(
        question,
        k=4
    )

    context = "\n\n".join(
        document.page_content for document in documents
    )

    if not context.strip():
        context = "No relevant information was found in the resume."

    
    response = conversation_chain.invoke(
        {
            "question": question,
            "context": context
        },
        config={
            "configurable": {
                "session_id": session_id
            }
        }
    )

    return response
