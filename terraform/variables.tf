variable "region" {
  default = "us-east-1"
}

variable "s3_bucket_name" {
  default = "bank-log-ingestion-bucket"
}

variable "lambda_function_name" {
  default = "s3-to-kafka-producer"
}
