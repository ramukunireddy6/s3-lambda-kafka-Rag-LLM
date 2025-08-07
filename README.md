# Bank Log Ingestion Pipeline with RAG

This project ingests bank security logs from S3 via Kafka, processes them into vector embeddings,
stores them in a vector database (MongoDB), and uses Retrieval-Augmented Generation (RAG) to query with LLMs.

## Modules:
- S3 to Kafka ingestion via Lambda
- Kafka Consumer to process logs into Parquet & embeddings
- Flask API with RAG using GPT-4
- Monitoring with Grafana
- Docker + Kubernetes deployment
- Terraform for AWS IaC
