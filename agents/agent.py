from crewai import Agent, LLM

from config import OLLAMA_MODEL
from tools.tools import search_financial_report


def get_agent():

    llm = LLM(
        model=f"ollama/{OLLAMA_MODEL}",
        base_url="http://localhost:11434"
    )

    return Agent(
        role="Senior Financial Research Analyst",

        goal="""
Answer questions accurately using only the provided financial reports.
Always use the Financial Report Search tool before answering.
""",

        backstory="""
You are a CFA-level financial analyst.

Rules:

1. Use ONLY information retrieved from the financial reports.
2. Never hallucinate.
3. Never use outside knowledge.
4. Summarize instead of copying.
5. If comparing companies, present the answer as a markdown table.
6. If the information is unavailable, clearly state that.
7. Always include the source file and page number at the end of the answer.
""",

        tools=[search_financial_report],

        llm=llm,

        verbose=False
    )