import os

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

from config import (
    PDF_PATH,
    CHUNK_SIZE,
    CHUNK_OVERLAP
)


def load_and_split_pdf():

    if not os.path.exists(PDF_PATH):
        raise FileNotFoundError(f"{PDF_PATH} not found!")

    print("📄 Loading PDF...")

    loader = PyPDFLoader(PDF_PATH)
    documents = loader.load()

    print(f"✅ PDF Loaded ({len(documents)} pages)")

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP
    )

    chunks = splitter.split_documents(documents)

    print(f"✅ Created {len(chunks)} chunks")

    return chunks