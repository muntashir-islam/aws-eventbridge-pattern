include {
  path = find_in_parent_folders()
}

dependency "lambda" {
  config_path = "../rds-reboot"
}

inputs = {
  lambda_arn          = dependency.lambda.outputs.lambda_arn
  schedule_expression = "cron(0 5 * * ? *)" # Every day at 5 AM UTC
}
