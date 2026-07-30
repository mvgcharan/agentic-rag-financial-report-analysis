import streamlit as st

from agents.agent import get_agent
from crewai import Task, Crew

# ---------------------------------------------------
# Page Configuration
# ---------------------------------------------------

st.set_page_config(
    page_title="Financial Agentic AI",
    page_icon="📊",
    layout="wide"
)

# ---------------------------------------------------
# Sidebar
# ---------------------------------------------------

st.sidebar.title("📊 Financial Agentic AI")

st.sidebar.markdown("""
### Multi-Company Annual Report Analysis

Analyze enterprise financial reports using **Agentic RAG** powered by local LLMs.

---

### Supported Companies

- Infosys
- TCS
- HCLTech
- Wipro

---

### Sample Questions

• Who is the CEO of Infosys?

• Compare Infosys and Wipro revenue growth.

• Compare TCS and HCLTech AI strategy.

• Which company invested the most in AI?

• Summarize Infosys FY2026.
""")

st.sidebar.divider()

st.sidebar.success(
    "CrewAI • LangChain • ChromaDB • Ollama"
)

if st.sidebar.button("🗑 Clear Chat"):
    st.session_state.messages = []
    st.rerun()

# ---------------------------------------------------
# Title
# ---------------------------------------------------

st.title("📊 Financial Agentic AI")

st.caption(
    "Multi-Company Annual Report Analysis using Agentic RAG"
)

# ---------------------------------------------------
# Metrics
# ---------------------------------------------------

col1, col2, col3, col4 = st.columns(4)

col1.metric("Companies", "4")
col2.metric("Reports", "5")
col3.metric("Pages", "2,144")
col4.metric("LLM", "Llama 3.2")

st.divider()

# ---------------------------------------------------
# Session State
# ---------------------------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "agent" not in st.session_state:
    st.session_state.agent = get_agent()

# ---------------------------------------------------
# Chat History
# ---------------------------------------------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ---------------------------------------------------
# User Input
# ---------------------------------------------------

question = st.chat_input(
    "Ask anything about the annual reports..."
)

if question:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner("Analyzing financial reports..."):

            task = Task(

                description=f"""
You are Financial Agentic AI.

Always use the Financial Report Search tool.

Answer ONLY using the retrieved financial reports.

If comparing companies:
- Compare every requested company.
- Use markdown tables whenever appropriate.
- Never hallucinate.
- If information is unavailable, clearly state it.

Question:

{question}
""",

                expected_output="""
A professional financial analysis based only on the retrieved documents.

Always include citations at the end.

Example:

Sources
-------
📄 infosys_2025.pdf | Page 17

📄 wipro_2025.pdf | Page 42
""",

                agent=st.session_state.agent

            )

            crew = Crew(
                agents=[st.session_state.agent],
                tasks=[task],
                verbose=False
            )

            result = crew.kickoff()

            st.markdown(result)

            st.session_state.messages.append(
                {
                    "role": "assistant",
                    "content": str(result)
                }
            )

# ---------------------------------------------------
# Footer
# ---------------------------------------------------

st.divider()

st.markdown(
    """
<div style="text-align:center;color:gray;font-size:14px;">

Financial Agentic AI • Built with Python • CrewAI • LangChain • ChromaDB • Ollama • Streamlit

</div>
""",
    unsafe_allow_html=True
)