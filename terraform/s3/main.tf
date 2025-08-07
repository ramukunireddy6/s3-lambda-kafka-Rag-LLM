resource "aws_s3_bucket" "log_bucket" {
  bucket = var.s3_bucket_name
}
