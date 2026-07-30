from agents.agent import get_agent
from crewai import Task, Crew

print("=" * 50)
print("Agentic RAG System Starting...")
print("=" * 50)

agent = get_agent()

while True:

    question = input("\nAsk a question (or type exit): ")

    if question.lower() == "exit":
        break

    task = Task(
        description=f"""
You MUST use the 'Financial Report Search' tool.

Workflow:
1. Search the financial reports.
2. Read ONLY the retrieved context.
3. Answer ONLY from the retrieved context.
4. Never use your own knowledge.
5. If the answer is not found, reply exactly:
   "The information is not available in the indexed financial reports."

Question:
{question}
""",

        expected_output="""
A professional answer based ONLY on the retrieved financial report context.

Requirements:
- Summarize instead of copying.
- Include company name.
- Include source file.
- Include page number.
- For comparison questions, create a markdown table.
""",

        agent=agent,
    )

    crew = Crew(
        agents=[agent],
        tasks=[task],
        verbose=False,
    )

    result = crew.kickoff()

    print("\nAnswer:\n")
    print(result)ex