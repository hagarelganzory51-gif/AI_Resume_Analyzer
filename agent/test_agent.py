
from rag.embeddings import get_embedding_model
from rag.vector_store import create_vector_store
from agent.resume_agent import create_resume_agent, run_resume_agent



chunks = [
    "The candidate knows Python and Java.",
    "The candidate has experience in Flutter development.",
    "The candidate built a mobile application using Flutter.",
    "The candidate knows HTML, CSS, and JavaScript."
]



embedding_model = get_embedding_model()



vector_store = create_vector_store(chunks, embedding_model)



agent_llm, search_tool = create_resume_agent(vector_store)



question = "What programming languages does the candidate know?"

answer = run_resume_agent(
    agent_llm,
    search_tool,
    question
)

print("\nAI Agent Answer:")
print(answer)
