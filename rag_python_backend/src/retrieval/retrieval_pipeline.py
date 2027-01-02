from src.retrieval.hybrid_rrf_retrieval import retrieve_hybrid_chunks
from src.retrieval.reranking import rerank_chunks
from src.retrieval.parent_retrieval import retrieve_parent_chunks


def retrieve_relevant_chunks(
    rewritten_query, 
    expanded_query,
    query_embedding,
    fileId, 
    owner, 
    ):

    
    hybrid_results = retrieve_hybrid_chunks(query_embedding, expanded_query, fileId, owner)

    reranked_result = rerank_chunks(rewritten_query, hybrid_results)

    parent_results = retrieve_parent_chunks(reranked_result, fileId, owner)

    return parent_results