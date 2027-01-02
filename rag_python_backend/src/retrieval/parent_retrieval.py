from src.clients.mongodb import mongo_db
from bson import ObjectId
from pprint import pprint


def retrieve_parent_chunk_db(parent_id, fileId, owner):

    return mongo_db["parent_chunks"].find_one({
        "_id": ObjectId(parent_id),
        "metadata.fileId": fileId,
        "metadata.owner": owner
    })


def retrieve_parent_chunks(chunks, fileId, owner ):

    threshold = 0.45
    matches = []
    retrieved_parent_ids = set()
 
    for chunk in chunks:

        if chunk["rerank_score"] < threshold:
            continue

        metadata = chunk["metadata"]
        parent_id = metadata.get("parentId")

        if parent_id:

            if parent_id in retrieved_parent_ids:
                continue

            parent = retrieve_parent_chunk_db(parent_id, fileId, owner)
            
            if parent is None:
                continue

            matches.append({
                "text" : parent["text"],
                "metadata": parent["metadata"],
                "rrf_score": chunk["rrf_score"],
                "rerank_score": chunk["rerank_score"]
            })

            retrieved_parent_ids.add(parent_id)

        else:
            matches.append(chunk)
        
    return matches


