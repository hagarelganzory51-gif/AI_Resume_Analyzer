
from embeddings import get_embedding_model
from vector_store import create_vector_store


chunks = [
    "Python is a programming language.",
    "The candidate has experience in Flutter development.",
    "The candidate knows HTML, CSS, and JavaScript.",
    "The candidate worked on a mobile application project."
]


embedding_model = get_embedding_model()


vector_store = create_vector_store(chunks, embedding_model)


results = vector_store.similarity_search(
    "What programming languages does the candidate know?",
    k=2
)

print("Vector Database Created Successfully!")

for result in results:
    print("\nResult:")
    print(result.page_content)
