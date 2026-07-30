from rag.pdf_loader import load_and_split_pdf
from rag.embedding import get_embedding_model
from rag.vector_store import create_vector_store
from rag.retriever import get_retriever

print("🚀 Initializing RAG Engine...")

chunks = load_and_split_pdf()

embedding_model = get_embedding_model()

vector_db = create_vector_store(
    chunks,
    embedding_model
)

retriever = get_retriever(vector_db)

print("✅ RAG Engine Ready!")