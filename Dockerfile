FROM python:3.10-slim
WORKDIR /app
COPY ./src /app
RUN pip install kafka-python pandas pyarrow sentence-transformers cohere openai pymongo flask
CMD ["python", "kafka_listener.py"]
