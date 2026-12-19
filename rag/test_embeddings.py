
from embeddings import get_embedding_model


embedding_model = get_embedding_model()


text = "Python is a programming language."


vector = embedding_model.embed_query(text)

print("Embedding created successfully!")
print("Vector length:", len(vector))
print("First 10 numbers:", vector[:10])
