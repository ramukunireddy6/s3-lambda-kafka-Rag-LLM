from kafka import KafkaConsumer
import json
import pandas as pd
from sentence_transformers import SentenceTransformer
from pymongo import MongoClient

consumer = KafkaConsumer(
    'bank-logs',
    bootstrap_servers=['localhost:9092'],
    value_deserializer=lambda x: json.loads(x.decode('utf-8'))
)

model = SentenceTransformer("all-MiniLM-L6-v2")
mongo = MongoClient("mongodb+srv://<USER>:<PASS>@cluster.mongodb.net/?retryWrites=true")
collection = mongo["banklogs"]["vectors"]

for message in consumer:
    log = message.value.get("content")
    path = message.value.get("path")

    embedding = model.encode(log)
    doc = {
        "path": path,
        "content": log,
        "embedding": embedding.tolist()
    }
    collection.insert_one(doc)
    print(f"Inserted: {path}")
