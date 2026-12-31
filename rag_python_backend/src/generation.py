
import json

from src.retrieval.retrieval_pipeline import retrieve_relevant_chunks
from src.query_processing.answer_generation import generate_llm_answer


def generate_answer(question, fileId, owner):
    # 1. Retrieve relevant chunks
    chunks = retrieve_relevant_chunks(question, fileId, owner)

    if not chunks:
        return {
            "answer": "I couldn't find this information in the document.",
            "sources": []
        }

    # 2. Convert the entire retrieved list into a JSON string
    context = json.dumps(chunks, ensure_ascii=False)

    # 3. Generate the answer
    answer = generate_llm_answer(context, question)

    # 4. Return the answer and metadata of all supplied chunks
    sources = []

    for chunk in chunks:

        sources.append({
            "metadata": chunk["metadata"],
            "rrf_score": chunk["rrf_score"],
            "rerank_score": chunk["rerank_score"]
        })

    return {
        "answer": answer,
        "sources": sources
    }