
from backend.pdf_reader import extract_text_from_pdf
from text_splitter import split_text
from embeddings import get_embedding_model
from vector_store import create_vector_store


def process_resume(pdf_path):


    text = extract_text_from_pdf(pdf_path)

    if not text.strip():
        raise ValueError("No text found in the PDF file.")


   
    chunks = split_text(text)


    
    embedding_model = get_embedding_model()


    
    vector_store = create_vector_store(chunks, embedding_model)

    return vector_store


def search_resume(vector_store, question):
    results = vector_store.similarity_search(
        question,
        k=3
    )

    return results
