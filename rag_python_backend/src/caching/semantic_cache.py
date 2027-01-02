from datetime import datetime, timezone
from src.clients.mongodb import mongo_db
CACHE_THRESHOLD = 0.98




def get_cached_answer(query_embedding, fileId, owner):

    pipeline = [
        {
            "$vectorSearch": {
                "index": "semantic_cache_index",
                "path": "embedding",
                "queryVector": query_embedding,
                "numCandidates": 20,
                "limit": 1,
                "filter": {
                    "owner": {"$eq": owner},
                    "fileId": {"$eq": fileId}
                }
            }
        },
        {
            "$project": {
                "_id": 0,
                "question": 1,
                "answer": 1,
                "sources": 1,
                "score": {"$meta": "vectorSearchScore"}
            }
        }
    ]

    results = list(mongo_db["semantic_cache"].aggregate(pipeline))

    if not results:
        return None

    result = results[0]

    print("Semantic cache hit: %s", result["score"])

    if result["score"] < CACHE_THRESHOLD:
        return None

    return {
        "answer": result["answer"],
        "sources": result["sources"]
    }


def save_cached_answer(
    question,
    question_embedding,
    fileId,
    owner,
    answer,
    sources
):

    cache_document = {
        "owner": owner,
        "fileId": fileId,
        "question": question,
        "embedding": question_embedding,
        "answer": answer,
        "sources": sources,
        "createdAt": datetime.now(timezone.utc)
    }

    mongo_db["semantic_cache"].insert_one(cache_document)

    print("Answer saved to semantic cache")