from langchain_huggingface import HuggingFaceEmbeddings
from config import EMBEDDING_MODEL


def get_embedding_model():
    print("Loading embedding model...")

    embedding_model = HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL
    )

    print("Embedding model loaded!")

    return embedding_model