from crewai.tools import tool

from rag.rag_engine import vector_db


COMPANIES = {
    "infosys": "infosys",
    "tcs": "TCS",
    "wipro": "wipro",
    "hcl": "HCLtech",
    "hcltech": "HCLtech",
}


def detect_companies(question: str):

    question = question.lower()

    companies = []

    for keyword, company in COMPANIES.items():

        if keyword in question and company not in companies:
            companies.append(company)

    return companies


@tool("Financial Report Search")
def search_financial_report(question: str) -> str:
    """
    Search one or more financial reports and return the
    most relevant context with citations.
    """

    companies = detect_companies(question)

    docs = []

    if companies:

        for company in companies:

            results = vector_db.similarity_search(
                question,
                k=4,
                filter={
                    "company": company
                }
            )

            docs.extend(results)

    else:

        docs = vector_db.similarity_search(
            question,
            k=5
        )

    if len(docs) == 0:
        return "No relevant information found."

    output = []

    for i, doc in enumerate(docs, start=1):

        output.append(
            f"""
=================================================

DOCUMENT {i}

Company:
{doc.metadata["company"]}

Source:
{doc.metadata["source_file"]}

Page:
{doc.metadata["page_number"]}

Content:
{doc.page_content}
"""
        )

    return "\n".join(output)