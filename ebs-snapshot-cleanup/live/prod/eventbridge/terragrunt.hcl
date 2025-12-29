include {
  path = find_in_parent_folders()
}

dependency "cleanup" {
  config_path = "../snapshot-cleanup"
}

inputs = {
  lambda_arn = dependency.cleanup.outputs.lambda_arn
}
