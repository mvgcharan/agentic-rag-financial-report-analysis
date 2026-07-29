from langchain_chroma import Chroma

from config import CHROMA_DB_PATH


def create_vector_store(chunks, embedding_model):

    print("Creating Chroma Vector Database...")

    vector_db = Chroma.from_documents(
        documents=chunks,
        embedding=embedding_model,
        persist_directory=CHROMA_DB_PATH
    )

    print("Vector Database Ready!")

    return vector_db