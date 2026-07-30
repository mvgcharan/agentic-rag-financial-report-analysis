import os

from langchain_chroma import Chroma

DB_DIRECTORY = "db"


def create_vector_store(chunks, embedding_model):

    if os.path.exists(DB_DIRECTORY):

        print("📂 Loading Existing Vector Database...")

        vector_db = Chroma(
            persist_directory=DB_DIRECTORY,
            embedding_function=embedding_model
        )

        return vector_db

    print("🆕 Creating New Vector Database...")

    vector_db = Chroma.from_documents(
        documents=chunks,
        embedding=embedding_model,
        persist_directory=DB_DIRECTORY
    )

    print("✅ Vector Database Saved!")

    return vector_db