import logging

from bson import ObjectId

from src.clients.aws import s3, S3_BUCKET_NAME
from src.clients.mongodb import mongo_db, mongo_client
from src.clients.openai import create_embedding_chunks
from src.textExtractor import extract_text
from src.chunking.factory import get_chunker

from src.ingestion.ingestion_repository import (
    get_file_document,
    mark_processing,
    save_ingestion_results,
    mark_failed
)


logger = logging.getLogger(__name__)


def ingest_document(file_id, s3_key, strategy):

    # 1. Fetch document metadata
    file_document = get_file_document(file_id)

    if file_document is None:
        logger.warning("File not found: %s", file_id)
        return

    if file_document["s3Key"] != s3_key:
        logger.warning("S3 key mismatch: %s", file_id)
        return

    if file_document["status"] == "COMPLETED":
        print("File already processed: %s", file_id)
        return



    owner = file_document["owner"]
    filename = file_document["filename"]
    mimetype = file_document["mimetype"]



    # 2. Update document status
    result = mark_processing(file_id, owner, s3_key)

    if result == 0:
        return
    print("Processing file: %s", file_id)



    # 3. Download document from S3
    s3_response = s3.get_object(
        Bucket=S3_BUCKET_NAME,
        Key=s3_key
    )

    try:
        file_content = s3_response["Body"].read()
    finally:
        s3_response["Body"].close()

    print("Downloaded %s bytes", len(file_content))



    # 4. Extract text
    extracted_sections = extract_text(file_content, filename)
    print( "Extracted %s sections",len(extracted_sections))


    create_chunks = get_chunker(strategy)
    # 5. Generate chunks
    parents = []
    if strategy == "parent_child":

        parents, chunks = create_chunks(
            extracted_sections,
            file_id,
            owner,
            filename,
            mimetype
        )
    else:
        chunks = create_chunks(
            extracted_sections,
            file_id,
            owner,
            filename,
            mimetype
        )

    if not chunks:

        mark_failed(
            file_id,
            owner,
            s3_key,
            "No valid chunks generated"
        )

        print("Created %s parents and %s chunks",len(parents),len(chunks))
        return 



    # 6. Generate embeddings
    chunks = create_embedding_chunks(chunks)
    print("Generated embeddings for %s chunks",len(chunks))

    # 7. Store parent chunks
    saved = save_ingestion_results(
    file_id,
    owner,
    s3_key,
    parents,
    chunks
)

    if saved:
        print("Completed ingestion: %s", file_id)
    else:
        print("Ingestion skipped: %s", file_id)