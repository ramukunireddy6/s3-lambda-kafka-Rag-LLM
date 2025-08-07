module "s3" {
  source = "./s3"
}

module "lambda" {
  source = "./lambda"
}

module "msk" {
  source = "./kafka-msk"
}

module "mongodb" {
  source = "./mongodb-atlas"
}
