import os

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

DOCUMENTS_FOLDER = "documents"


def load_and_split_pdf():

    all_documents = []

    print("📄 Loading PDFs...")

    if not os.path.exists(DOCUMENTS_FOLDER):
        raise FileNotFoundError(
            f"{DOCUMENTS_FOLDER} folder not found!"
        )

    pdf_files = sorted(
        [
            file
            for file in os.listdir(DOCUMENTS_FOLDER)
            if file.endswith(".pdf")
        ]
    )

    if not pdf_files:
        raise FileNotFoundError(
            "No PDF files found inside documents folder."
        )

    for file in pdf_files:

        pdf_path = os.path.join(DOCUMENTS_FOLDER, file)

        loader = PyPDFLoader(pdf_path)

        documents = loader.load()

        filename = os.path.splitext(file)[0]
        company = filename.split("_")[0]

        for doc in documents:

            doc.metadata["company"] = company
            doc.metadata["source_file"] = file
            doc.metadata["page_number"] = doc.metadata["page"] + 1

        all_documents.extend(documents)

        print(f"✅ Loaded {company} ({len(documents)} pages)")

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = splitter.split_documents(all_documents)

    print(f"\n✅ Total Chunks: {len(chunks)}")

    print("\n========== SAMPLE METADATA ==========\n")

    for i, chunk in enumerate(chunks[:5], start=1):

        print(f"Chunk {i}")

        print(chunk.metadata)

        print("-" * 50)

    return chunks