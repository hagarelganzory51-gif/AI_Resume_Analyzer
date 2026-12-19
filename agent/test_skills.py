
from rag.embeddings import get_embedding_model
from rag.vector_store import create_vector_store
from agent.skills_analyzer import analyze_skills



chunks = [
    "The candidate knows Python and Java.",
    "The candidate has experience in Flutter development.",
    "The candidate built a mobile application using Flutter.",
    "The candidate knows HTML, CSS, and JavaScript.",
    "The candidate uses Git and GitHub."
]


embedding_model = get_embedding_model()


vector_store = create_vector_store(
    chunks,
    embedding_model,
    resume_id="skills_test"
)


result = analyze_skills(vector_store)

print("\n===== SKILLS ANALYSIS =====\n")
print(result)
