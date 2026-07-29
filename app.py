from pdf_loader import load_and_split_pdf
from embedding import get_embedding_model
from vector_store import create_vector_store
from retriever import get_retriever
from agent import get_llm

print("=" * 50)
print("Agentic RAG System Starting...")
print("=" * 50)

chunks = load_and_split_pdf()

embedding_model = get_embedding_model()

vector_db = create_vector_store(
    chunks,
    embedding_model
)

retriever = get_retriever(vector_db)

llm = get_llm()

print("\nSystem Ready!")

while True:

    question = input("\nAsk a question (or type exit): ")

    if question.lower() == "exit":
        break

    docs = retriever.invoke(question)

    context = "\n\n".join(
        [doc.page_content for doc in docs]
    )

    prompt = f"""
You are a financial report assistant.

Answer ONLY from the provided context.

Context:
{context}

Question:
{question}
"""

    response = llm.invoke(prompt)

    print("\nAnswer:\n")
    print(response.content)