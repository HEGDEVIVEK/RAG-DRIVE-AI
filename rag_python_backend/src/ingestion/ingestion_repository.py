from bson import ObjectId

from src.clients.mongodb import mongo_db, mongo_client


def get_file_document(file_id):

    return mongo_db["files"].find_one({
        "_id": ObjectId(file_id)
    })


def mark_processing(file_id, owner, s3_key):

    result = mongo_db["files"].update_one(
        {
            "_id": ObjectId(file_id),
            "owner": owner,
            "s3Key": s3_key,
            "status": {"$ne": "COMPLETED"}
        },
        {"$set": {"status": "PROCESSING"}}
    )

    return result.matched_count


def save_ingestion_results(file_id, owner, s3_key, parents, chunks):

    def save_transaction(session):

        result = mongo_db["files"].update_one(
            {
                "_id": ObjectId(file_id),
                "owner": owner,
                "s3Key": s3_key,
                "status": "PROCESSING"
            },
            {"$set": {"status": "COMPLETED"}},
            session=session
        )

        if result.matched_count == 0:
            return False

        chunk_filter = {
            "metadata.fileId": file_id,
            "metadata.owner": owner
        }

        mongo_db["vector_chunks"].delete_many(
            chunk_filter, session=session
        )

        mongo_db["parent_chunks"].delete_many(
            chunk_filter, session=session
        )

        if parents:
            mongo_db["parent_chunks"].insert_many(
                parents, session=session
            )

        mongo_db["vector_chunks"].insert_many(
            chunks, session=session
        )

        return True

    with mongo_client.start_session() as session:

        return session.with_transaction(save_transaction)


def mark_failed(file_id, owner, s3_key, reason):

    result = mongo_db["files"].update_one(
        {
            "_id": ObjectId(file_id),
            "owner": owner,
            "s3Key": s3_key,
            "status": "PROCESSING"
        },
        {
            "$set": {
                "status": "FAILED",
                "lastError": reason
            }
        }
    )

    return result.matched_count > 0