from config import TOP_K_RESULTS


def get_retriever(vector_db):

    retriever = vector_db.as_retriever(
        search_kwargs={"k": TOP_K_RESULTS}
    )

    return retriever
