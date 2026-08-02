# 📊 Financial Agentic AI

An **Agentic Retrieval-Augmented Generation (RAG)** application that enables users to analyze multiple company annual reports using natural language.

Financial Agentic AI combines **CrewAI, LangChain, ChromaDB, Ollama, and Streamlit** to retrieve relevant financial information and generate evidence-based responses with page-level citations.

---

# 📸 Demo

## Home Screen

![Home](assets/home.png)

---

## CEO Query

![CEO Query](assets/ceo_query.png)

---

## Company Comparison

![Comparison](assets/comparison.png)

---

# ✨ Features

- 📄 Analyze multiple company annual reports
- 🤖 Agentic AI workflow using CrewAI
- 🔍 Retrieval-Augmented Generation (RAG)
- 🧠 Local LLM inference with Ollama (Llama 3.2)
- 📚 Semantic search using ChromaDB
- 📊 Multi-company financial comparison
- 📑 Automatic page-level source citations
- 💬 Interactive Streamlit web interface
- ⚡ Modular and scalable project architecture
- 🔒 Fully local execution (No OpenAI API required)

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
                    User
                      │
                      ▼
              Streamlit Interface
                      │
                      ▼
               CrewAI Financial Agent
                      │
                      ▼
         Financial Report Search Tool
                      │
                      ▼
            ChromaDB Vector Search
                      │
                      ▼
        Sentence Transformer Embeddings
                      │
                      ▼
            Company Annual Reports
```

---

# 📂 Project Structure

```text
Financial-Agentic-AI
│
├── agents/
│   └── agent.py
│
├── assets/
│   ├── home.png
│   ├── ceo_query.png
│   └── comparison.png
│
├── documents/
│
├── rag/
│   ├── embedding.py
│   ├── pdf_loader.py
│   ├── rag_engine.py
│   ├── retriever.py
│   └── vector_store.py
│
├── tools/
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

## Clone the repository

```bash
git clone https://github.com/mvgcharan/financial-agentic-ai.git
cd financial-agentic-ai
```

---

## Create a virtual environment

### macOS / Linux

```bash
python -m venv venv
source venv/bin/activate
```

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

---

## Install dependencies

```bash
pip install -r requirements.txt
```

---

## Install Ollama

Download Ollama:

https://ollama.com

Pull the required model:

```bash
ollama pull llama3.2
```

---

## Add Financial Reports

Create a folder named:

```text
documents/
```

Place your company annual reports inside it.

Example:

```text
documents/
├── infosys_2026.pdf
├── infosys_2025.pdf
├── TCS_2025.pdf
├── HCLtech_2025.pdf
└── wipro_2025.pdf
```

---

## Run the application

```bash
streamlit run streamlit_app.py
```

---

# 💡 Example Questions

- Who is the CEO of Infosys?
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

This project is licensed under the **MIT License**.

---

# 👨‍💻 Author

**Charan M**
Aspiring Data & AI Engineer