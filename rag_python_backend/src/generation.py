
import json

from src.retrieval.retrieval_pipeline import retrieve_relevant_chunks
from src.query_processing.answer_generation import generate_llm_answer

from src.guardrails.input_guardrail import validate_query
from src.guardrails.output_guardrail import validate_answer

from src.query_processing.query_rewriting import rewrite_query
from src.query_processing.query_expansion import expand_query

from src.clients.openai import create_embedding_question
from src.caching.semantic_cache import get_cached_answer, save_cached_answer


def generate_answer(question, fileId, owner):

    # 1. Input gaurdrail
    validation = validate_query(question)

    if not validation.is_valid:
        return {
            "answer": validation.reason,
            "sources": []
        }


    # 2. Query rewriting and embedding
    rewritten_query = rewrite_query(question)

    query_embedding = create_embedding_question(rewritten_query)

    cached_answer = get_cached_answer(
        query_embedding,
        fileId,
        owner
    )

    if cached_answer is not None:
        print("Semantic cache HIT")
        return cached_answer

    print("Semantic cache MISS")

    expanded_query = expand_query(rewritten_query)


  
    # 2. Retrieve relevant chunks
    chunks = retrieve_relevant_chunks(
        rewritten_query,
        expanded_query, 
        query_embedding,
        fileId, 
        owner, 
    )

    if not chunks:
        return {
            "answer": "I couldn't find this information in the document.",
            "sources": []
        }


    # 3. Convert the entire retrieved list into a JSON string
    context = json.dumps(chunks, ensure_ascii=False)
    


    # 4. Generate the answer
    answer = generate_llm_answer(context, rewritten_query)


    # 5.  Output gaurdrail 
    validation = validate_answer(rewritten_query, context, answer)
    if not validation.is_valid:
        return {
            "answer": validation.reason,
            "sources": []
        }


    # 6. Return the answer and metadata of all supplied chunks
    sources = []

    for chunk in chunks:

        sources.append({
            "metadata": chunk["metadata"],
            "rrf_score": chunk["rrf_score"],
            "rerank_score": chunk["rerank_score"]
        })

    save_cached_answer(
        rewritten_query,
        query_embedding,
        fileId,
        owner,
        answer,
        sources
    )

    print("Answer saved to semantic cache")

    return {
        "answer": answer,
        "sources": sources
    }