
from embeddings import get_embedding_model
from vector_store import create_vector_store
from qa_chain import answer_question


chunks = [
    "The candidate knows Python and Java.",
    "The candidate has experience in Flutter development.",
    "The candidate built a mobile application using Flutter.",
    "The candidate knows HTML, CSS, and JavaScript."
]


embedding_model = get_embedding_model()


vector_store = create_vector_store(chunks, embedding_model)


question = "What programming languages does the candidate know?"


answer = answer_question(vector_store, question)

print("\nAI Resume Analyzer Answer:")
print(answer)
