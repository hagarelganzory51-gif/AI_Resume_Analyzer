
from langchain_chroma import Chroma


def create_vector_store(chunks, embedding_model, resume_id="default"):

    vector_store = Chroma.from_texts(
        texts=chunks,
        embedding=embedding_model,
        collection_name=f"resume_{resume_id}",
        persist_directory=f"chroma_db/{resume_id}"
    )

    return vector_store
