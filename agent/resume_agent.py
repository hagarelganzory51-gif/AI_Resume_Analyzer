
import os

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.tools import tool
from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    ToolMessage
)

from agent.reflection import review_answer

load_dotenv()


def create_resume_agent(vector_store):

    @tool
    def search_resume(query: str) -> str:
        """Search the resume for information related to a question."""

        results = vector_store.similarity_search(
            query,
            k=3
        )

        if not results:
            return "No relevant information found in the resume."

        return "\n\n".join(
            document.page_content for document in results
        )

    llm = ChatGoogleGenerativeAI(
        model="gemini-3.5-flash-lite",
        google_api_key=os.getenv("GOOGLE_API_KEY")
    )

    agent_llm = llm.bind_tools([search_resume])

    return agent_llm, search_resume


def run_resume_agent(agent_llm, search_tool, question):

    messages = [
        SystemMessage(
            content=(
                "You are an AI Resume Analyzer. "
                "Search the resume before answering. "
                "You may perform multiple searches to collect "
                "enough information. "
                "Use only retrieved resume information. "
                "Never invent skills or experience. "
                "If information is missing, clearly say so."
            )
        ),
        HumanMessage(content=question)
    ]

    retrieved_context = []

    max_iterations = 5

    for iteration in range(max_iterations):

        response = agent_llm.invoke(messages)

        messages.append(response)

        if not response.tool_calls:

            resume_context = "\n\n".join(
                retrieved_context
            )

            if not resume_context.strip():
                return (
                    "I could not retrieve enough information "
                    "from the resume to answer this question."
                )

            reviewed_answer = review_answer(
                question,
                resume_context,
                response.text
            )

            return reviewed_answer

        for tool_call in response.tool_calls:

            if tool_call["name"] == "search_resume":

                result = search_tool.invoke(
                    tool_call["args"]
                )

                retrieved_context.append(result)

                messages.append(
                    ToolMessage(
                        content=result,
                        tool_call_id=tool_call["id"]
                    )
                )

    return (
        "The agent reached its maximum number of search steps. "
        "Please ask a more specific question."
    )
