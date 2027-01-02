import os
import boto3
from dotenv import load_dotenv
from botocore.config import Config


load_dotenv()

aws_config = Config(
    retries={
        "mode": "standard",
        "total_max_attempts": 3
    },
    connect_timeout=10,
    read_timeout=60
)

S3_BUCKET_NAME = os.getenv("S3_BUCKET_NAME")

s3 = boto3.client(
    "s3",
    region_name=os.getenv("AWS_REGION"),
    aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID"),
    aws_secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY"),
    config=aws_config
)
s3.head_bucket(Bucket=S3_BUCKET_NAME)
print("S3 connected successfully")



SQS_QUEUE_URL = os.environ["SQS_QUEUE_URL"]
sqs = boto3.client(
    "sqs",
    region_name=os.environ["AWS_REGION"],
    aws_access_key_id=os.environ["AWS_ACCESS_KEY_ID"],
    aws_secret_access_key=os.environ["AWS_SECRET_ACCESS_KEY"],
    config=aws_config
)
sqs.get_queue_attributes(
    QueueUrl=SQS_QUEUE_URL,
    AttributeNames=["QueueArn"],
)
print("SQS queue access verified successfully")