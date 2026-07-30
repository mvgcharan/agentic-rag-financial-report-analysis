# 📊 Financial Agentic AI

An **Agentic Retrieval-Augmented Generation (RAG)** application that enables users to analyze multiple company annual reports using natural language.

Financial Agentic AI combines **CrewAI**, **LangChain**, **ChromaDB**, **Ollama**, and **Streamlit** to retrieve relevant financial information and generate evidence-based responses with page-level citations.

---

# 📸 Demo

## Home Screen

![Home](assets/home.png)

---

## CEO Query

![CEO Query](assets/ceo-query.png)

---

## Company Comparison

![Comparison](assets/comparison.png)

---

# ✨ Features

- 📄 Multi-company annual report analysis
- 🤖 Agentic AI workflow using CrewAI
- 🔍 Retrieval-Augmented Generation (RAG)
- 🧠 Local LLM inference using Ollama (Llama 3.2)
- 📚 Semantic search with ChromaDB
- 📊 Financial report comparison across companies
- 📑 Automatic page-level source citations
- 💬 Interactive Streamlit chat interface
- ⚡ Modular Python architecture
- 🔒 Completely local execution (No OpenAI API required)

---

# 🛠 Tech Stack

| Category | Technology |
|-----------|------------|
| Programming Language | Python |
| Agent Framework | CrewAI |
| RAG Framework | LangChain |
| Vector Database | ChromaDB |
| Embedding Model | all-MiniLM-L6-v2 |
| Local LLM | Ollama (Llama 3.2) |
| User Interface | Streamlit |

---

# 📁 Supported Companies

- Infosys
- TCS
- HCLTech
- Wipro

---

# 🏗 Architecture

```text
                    Annual Reports (PDFs)
                              │
                              ▼
                      PDF Document Loader
                              │
                              ▼
                    Recursive Text Chunking
                              │
                              ▼
                   Sentence Transformer Embeddings
                              │
                              ▼
                     Chroma Vector Database
                              │
                              ▼
                    Semantic Similarity Search
                              │
                              ▼
                 Financial Report Search Tool
                              │
                              ▼
                     CrewAI Financial Agent
                              │
                              ▼
                  Ollama (Llama 3.2 Local LLM)
                              │
                              ▼
       Professional Financial Answer with Source Citations
```

---

# 📂 Project Structure

```text
Financial-Agentic-AI
│
├── agents
│   └── agent.py
│
├── assets
│   ├── home.png
│   ├── ceo-query.png
│   └── comparison.png
│
├── documents
│   ├── HCLtech_2025.pdf
│   ├── infosys_2025.pdf
│   ├── infosys_2026.pdf
│   ├── TCS_2025.pdf
│   └── wipro_2025.pdf
│
├── rag
│   ├── embedding.py
│   ├── pdf_loader.py
│   ├── rag_engine.py
│   ├── retriever.py
│   └── vector_store.py
│
├── tools
│   └── tools.py
│
├── LICENSE
├── README.md
├── app.py
├── streamlit_app.py
├── config.py
├── requirements.txt
└── .gitignore
```

---

# 🚀 Installation

## Clone the Repository

```bash
git clone https://github.com/<your-username>/financial-agentic-ai.git
```

Move into the project directory

```bash
cd financial-agentic-ai
```

---

## Create a Virtual Environment

```bash
python -m venv venv
```

### macOS / Linux

```bash
source venv/bin/activate
```

### Windows

```bash
venv\Scripts\activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Install Ollama

Download Ollama:

https://ollama.com

Pull the Llama model

```bash
ollama pull llama3.2
```

---

## Run the Application

```bash
streamlit run streamlit_app.py
```

---

# 💡 Example Questions

- Who is the CEO of Infosys?
- Who is the CEO of HCLTech?
- Compare Infosys and Wipro revenue growth.
- Compare TCS and HCLTech AI strategy.
- Which company invested the most in AI?
- Summarize Infosys FY2026.
- Compare ESG initiatives across companies.
- What business risks are highlighted by TCS?

---

# 🎯 Skills Demonstrated

- Python
- Agentic AI
- Retrieval-Augmented Generation (RAG)
- CrewAI
- LangChain
- ChromaDB
- Semantic Search
- Vector Databases
- Prompt Engineering
- Local LLM Deployment
- Streamlit
- Financial Document Analysis

---

# 🔮 Future Improvements

- Hybrid Search (Keyword + Semantic Search)
- Financial Dashboard
- PDF Report Export
- Multi-Agent Collaboration
- Support for Additional Companies
- Cloud Deployment
- Authentication & User Management

---

# 📄 License

This project is licensed under the MIT License.

---

# 👨‍💻 Author

**Charan M**

Electronics & Communication Engineering Graduate

Aspiring Data & AI Engineer

Bengaluru, India

