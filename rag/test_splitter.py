
from text_splitter import split_text

sample_text = """
Python is a programming language.
It is used in web development and artificial intelligence.
LangChain helps developers build applications using language models.
RAG allows AI systems to retrieve information from documents.
""" * 20

chunks = split_text(sample_text)

print("Number of chunks:", len(chunks))

for i, chunk in enumerate(chunks):
    print(f"\nChunk {i + 1}:")
    print(chunk)
