resource "aws_msk_cluster" "msk" {
  cluster_name           = "bank-msk-cluster"
  kafka_version          = "2.8.1"
  number_of_broker_nodes = 2
}
