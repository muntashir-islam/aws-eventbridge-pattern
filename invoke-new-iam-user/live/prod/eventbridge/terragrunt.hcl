include {
  path = find_in_parent_folders()
}

dependency "lambda" {
  config_path = "../iam-alert"
}

inputs = {
  lambda_arn = dependency.lambda.outputs.lambda_arn
}
