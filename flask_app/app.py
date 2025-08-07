from flask import Flask, request, jsonify
from sentence_transformers import SentenceTransformer
from pymongo import MongoClient
import openai

app = Flask(__name__)
model = SentenceTransformer("all-MiniLM-L6-v2")
mongo = MongoClient("mongodb+srv://<USER>:<PASS>@cluster.mongodb.net/?retryWrites=true")
collection = mongo["banklogs"]["vectors"]
openai.api_key = "OPENAI_API_KEY"

@app.route('/ask', methods=['POST'])
def ask():
    question = request.json.get("question", "")
    query_embedding = model.encode(question)

    results = collection.aggregate([
        {"$vectorSearch": {
            "queryVector": query_embedding.tolist(),
            "path": "embedding",
            "numCandidates": 100,
            "limit": 5
        }}
    ])
    context = "
".join([doc["content"] for doc in results])
    prompt = f"Context:
{context}

Question:
{question}"

    completion = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}]
    )
    return jsonify({"response": completion["choices"][0]["message"]["content"]})
