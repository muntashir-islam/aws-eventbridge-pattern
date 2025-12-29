locals {
  region = "us-east-1"
}

terraform {
  source = "../../modules//${path_relative_to_include()}"
}

inputs = {
  region = local.region
} 