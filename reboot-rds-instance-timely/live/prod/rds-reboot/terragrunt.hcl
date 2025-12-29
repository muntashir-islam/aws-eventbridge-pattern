include {
  path = find_in_parent_folders()
}

inputs = {
  function_name   = "rds-reboot-lambda"
  region          = "us-east-1"
  rds_instances   = ["mydb1", "mydb2"]
  alert_email     = "ops@company.com"
  alert_phone     = "+15551234567"
  send_notification = "true"
}
