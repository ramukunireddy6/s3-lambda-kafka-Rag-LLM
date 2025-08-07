import pandas as pd
import pyarrow.parquet as pq
from sentence_transformers import SentenceTransformer
import cohere
import openai

cohere_client = cohere.Client("COHERE_API_KEY")
openai.api_key = "OPENAI_API_KEY"

model = SentenceTransformer("all-MiniLM-L6-v2")
table = pq.read_table("parsed_logs/sample.csv.parquet")
df = table.to_pandas()

df["embedding"] = df["log_message"].apply(lambda x: model.encode(x))
results = cohere_client.rerank(query="suspicious activity", documents=df["log_message"].tolist(), top_n=3)

top_docs = [r.document for r in results.results]
completion = openai.ChatCompletion.create(
    model="gpt-4",
    messages=[{"role": "system", "content": "Analyze suspicious activity"}, {"role": "user", "content": str(top_docs)}]
)
print(completion["choices"][0]["message"]["content"])
