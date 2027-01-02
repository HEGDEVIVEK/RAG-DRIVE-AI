from src.retrieval.dense_retrieval import retrieve_dense_chunks
from src.retrieval.bm25_retrieval import retrieve_bm25_chunks


def retrieve_hybrid_chunks(
    query_embedding, 
     expanded_query,
    fileId, 
    owner
    ):

    rrf_k = 60

    dense_result = retrieve_dense_chunks(query_embedding, fileId, owner)
    bm25_result = retrieve_bm25_chunks(expanded_query, fileId, owner)


    fused_results = {}

    for results in [dense_result, bm25_result]:

        seen = set()

        for rank, chunk in enumerate(results, start=1):

            metadata = chunk["metadata"]

            chunk_key = (
                metadata["owner"],
                metadata["fileId"],
                metadata["chunkIndex"]
            )

            if chunk_key in seen:
                continue

            seen.add(chunk_key)

            if chunk_key not in fused_results:

                fused_results[chunk_key] = {
                    "text" : chunk["text"],
                    "metadata" : metadata,
                    "rrf_score" : 0.0
                }

            fused_results[chunk_key]["rrf_score"] += (1 / (rrf_k + rank))
    
    ranked_results = sorted(
        fused_results.values(),
        key=lambda result: result["rrf_score"],
        reverse=True
    )

    return ranked_results
    
