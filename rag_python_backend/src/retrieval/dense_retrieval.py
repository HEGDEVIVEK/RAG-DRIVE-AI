from src.clients.mongodb import mongo_db


def retrieve_dense_chunks(query_embedding, fileId, owner):
    print("Retrieving relevant chunks...")

    k = 3
    oversampling_factor=20
   
    pipeline = [
        {
            "$vectorSearch": {
                "index": "dense_vector_index",
                "path": "embedding",
                "queryVector": query_embedding,
                "numCandidates": k * oversampling_factor,
                "limit": k,
                "filter": {
                    "metadata.owner": {"$eq": owner},
                    "metadata.fileId": {"$eq": fileId}
                }
            }
        },
        {
            "$project": {
                "_id": 0,
                "text": 1,
                "metadata": 1,
                "score": {"$meta": "vectorSearchScore"}
            }
        }
    ]

    return list(mongo_db["vector_chunks"].aggregate(pipeline))




    







# vector_store = MongoDBAtlasVectorSearch(
#     collection=mongo_db["vector_chunks"],
#     embedding=embedding_model,
#     index_name="dense_vector_index",
#     text_key="text",
#     embedding_key="embedding",
#     relevance_score_fn="cosine",
#     auto_create_index=False,
# )


# results = vector_store.similarity_search_with_score(
#     query=question,
#     k=10,
#     ovesampling_factor=20,
#     pre_filter={
#         "metadata.owner":{"$eq": owner},
#         "metadata.fileId":{"$eq": fileId},
#     }
# )
