# 📄 Agentic RAG Financial Report Analysis

An end-to-end Retrieval-Augmented Generation (RAG) application that allows users to ask natural language questions about a company's annual report. The system retrieves the most relevant information from the report using semantic search and generates accurate answers using a local Large Language Model (LLM).

---

## 🚀 Features

- 📄 Load and process PDF annual reports
- ✂️ Intelligent text chunking
- 🧠 Semantic embeddings using Hugging Face
- 🗂️ ChromaDB vector database
- 🔍 Semantic similarity search
- 🤖 Local LLM powered by Ollama (Llama 3.2)
- 💬 Interactive command-line chatbot
- 🏗️ Modular project architecture

---

## 🏗️ Architecture

```text
                 User Question
                      │
                      ▼
                 Retriever
                      │
                      ▼
             Chroma Vector DB
                      │
                      ▼
          Relevant Document Chunks
                      │
                      ▼
             Llama 3.2 (Ollama)
                      │
                      ▼
                Final Answer
```

---

## 📂 Project Structure

```
Agentic-RAG/
│
├── app.py
├── agent.py
├── config.py
├── embedding.py
├── pdf_loader.py
├── retriever.py
├── vector_store.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── company_db/
└── annual-report.pdf
```

---

## 🛠️ Tech Stack

- Python
- LangChain
- ChromaDB
- Hugging Face Embeddings
- Ollama
- Llama 3.2
- Sentence Transformers

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/mvgcharan/agentic-rag-financial-report-analysis.git
```

Move into the project:

```bash
cd agentic-rag-financial-report-analysis
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it:

### macOS/Linux

```bash
source venv/bin/activate
```

### Windows

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Install and start Ollama:

```bash
ollama serve
```

Download the model:

```bash
ollama pull llama3.2
```

Run the application:

```bash
python app.py
```

---

## 💬 Example Questions

- Who is the CEO?
- Summarize the annual report.
- What are the major business risks?
- What are the financial highlights?
- What are the company's future growth plans?

---

## 🔮 Future Improvements

- CrewAI integration
- True Agentic RAG
- Multi-document support
- Chat memory
- Streamlit web interface
- Source citations
- Hybrid search
- Docker support

---

## 👨‍💻 Author

**Charan M**

GitHub:
https://github.com/mvgcharan

---

## ⭐ If you found this project useful, consider giving it a star.