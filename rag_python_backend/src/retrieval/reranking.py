from src.clients.voyage import voyage_client


def rerank_chunks(question, chunks):

    if not chunks:
        return []

    documents = []

    for chunk in chunks:
        documents.append(chunk["text"])

    
    response = voyage_client.rerank(
        query=question,
        documents=documents,
        model="rerank-3-lite"
    )

    reranked_chunks = []


    for result in response.results:

        chunk = chunks[result.index]

        reranked_chunks.append({
            **chunk,
            "rerank_score": result.relevance_score
        })

    return reranked_chunks


