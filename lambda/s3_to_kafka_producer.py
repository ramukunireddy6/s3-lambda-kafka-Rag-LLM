import json
import boto3
from kafka import KafkaProducer

producer = KafkaProducer(
    bootstrap_servers=['<MSK_BROKER_ENDPOINT>:9092'],
    value_serializer=lambda x: json.dumps(x).encode('utf-8')
)

s3 = boto3.client('s3')

def lambda_handler(event, context):
    for record in event['Records']:
        bucket = record['s3']['bucket']['name']
        key = record['s3']['object']['key']

        obj = s3.get_object(Bucket=bucket, Key=key)
        content = obj['Body'].read().decode('utf-8')

        producer.send("bank-logs", value={
            "path": f"s3://{bucket}/{key}",
            "content": content[:1000]  # Optional preview
        })

        print(f"Sent log from {key} to Kafka")
