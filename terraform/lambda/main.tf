resource "aws_lambda_function" "s3_to_kafka" {
  function_name = var.lambda_function_name
  role          = aws_iam_role.lambda_exec.arn
  handler       = "lambda_function.lambda_handler"
  runtime       = "python3.10"
  filename      = "function.zip"
  source_code_hash = filebase64sha256("function.zip")
}
