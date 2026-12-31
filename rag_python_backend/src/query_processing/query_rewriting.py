from src.clients.openai import llm_model
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser


prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are a search query rewriting assistant for a RAG system.

        Rewrite the user's question to improve document retrieval.

        Rules:
        - Preserve the original meaning and intent.
        - Remove unnecessary conversational words.
        - Retain important keywords, names, dates and constraints.
        - Do not introduce new information.
        - Do not answer the question.
        - Return only the rewritten query.

        Example:
        Input: Tell me about John's AWS credential.
        Output: John's AWS credential
        """
    ),
    ("human", "{question}")
])

chain = prompt | llm_model | StrOutputParser()


def rewrite_query(question):

    rewritten_query = chain.invoke({
        "question" : question
    })

    return rewritten_query.strip() or question
