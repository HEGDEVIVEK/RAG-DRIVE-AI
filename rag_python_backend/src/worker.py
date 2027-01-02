import json
import os
import logging

from src.clients.aws import sqs, SQS_QUEUE_URL, s3
from src.clients.mongodb import mongo_client
from src.ingestion.ingestion_pipeline import ingest_document


logger = logging.getLogger(__name__)


def run_worker():

    strategy = os.getenv("CHUNKING_STRATEGY", "recursive")

    print(
        "Worker started with chunking strategy: %s",
        strategy
    )

    while True:

        response = sqs.receive_message(
            QueueUrl=SQS_QUEUE_URL,
            MaxNumberOfMessages=1,
            WaitTimeSeconds=20,
            VisibilityTimeout=300
        )

        messages = response.get("Messages", [])

        for message in messages:

            file_id = None

            try:

                body = json.loads(message["Body"])

                file_id = body["fileId"]
                s3_key = body["s3Key"]

                print("Received file: %s", file_id)

                ingest_document(
                    file_id,
                    s3_key,
                    strategy
                )

                sqs.delete_message(
                    QueueUrl=SQS_QUEUE_URL,
                    ReceiptHandle=message["ReceiptHandle"]
                )

                print(
                    "Deleted SQS message for file: %s",
                    file_id
                )

            except Exception:

                logger.exception(
                    "Error processing file: %s",
                    file_id
                )


if __name__ == "__main__":

    try:
        run_worker()

    except KeyboardInterrupt:
        print("Worker stopped")

    finally:
        sqs.close()
        s3.close()
        mongo_client.close()