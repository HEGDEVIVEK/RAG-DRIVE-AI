from src.clients.mongodb import mongo_db


def retrieve_bm25_chunks(expanded_query, fileId, owner):

    k = 3

    pipeline = [
        {
            "$search": {
                "index": "bm25_index",
                "compound": {
                    "must": [
                        {
                            "text": {
                                "query": expanded_query,
                                "path": "text",
                                "synonyms": "rag_synonyms",
                                "matchCriteria": "any"
                            }
                        }
                    ],
                    "filter": [
                        {
                            "equals": {
                                "path": "metadata.owner",
                                "value": owner
                            }
                        },
                        {
                            "equals": {
                                "path": "metadata.fileId",
                                "value": fileId
                            }
                        }
                    ]
                }
            }
        },
        {"$limit": k},
        {
            "$project": {
                "_id": 0,
                "text": 1,
                "metadata": 1,
                "score": {"$meta": "searchScore"}
            }
        }
    ]

    return list(mongo_db["vector_chunks"].aggregate(pipeline))