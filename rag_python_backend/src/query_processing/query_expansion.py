from src.clients.openai import llm_model
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser


prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are a query expansion assistant for a RAG system.

        Expand the query using the provided document context.

        Rules:
        - Preserve the original intent and important keywords.
        - Add up to 3 highly relevant terms.
        - Use the document context to resolve ambiguity.
        - Do not expand into unrelated meanings.
        - If uncertain, return the original query.
        - Do not answer the question.
        - Return only the expanded query.
        """
    ),
    (
        "human",
        """
        Search query: {question}
        """
    )
])

chain = prompt | llm_model | StrOutputParser()


def expand_query(question):

    expanded_query = chain.invoke({
        "question": question
    })

    return expanded_query.strip() or question
