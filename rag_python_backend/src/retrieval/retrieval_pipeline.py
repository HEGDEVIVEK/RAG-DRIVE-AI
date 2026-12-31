from src.retrieval.hybrid_rrf_retrieval import retrieve_hybrid_chunks
from src.retrieval.reranking import rerank_chunks
from src.retrieval.parent_retrieval import retrieve_parent_chunks
from src.query_processing.query_expansion import expand_query
from src.query_processing.query_rewriting import rewrite_query



def retrieve_relevant_chunks(question, fileId, owner):

    rrf_k = 60
    k = 3
    threshold = 0.45

    rewritten_query = rewrite_query(question)

    expanded_query = expand_query(rewritten_query)

    hybrid_results = retrieve_hybrid_chunks(rewritten_query, fileId, owner, rrf_k, k, expanded_query )

    reranked_result = rerank_chunks(rewritten_query, hybrid_results)

    parent_results = retrieve_parent_chunks(reranked_result, fileId, owner, threshold)

    return parent_results