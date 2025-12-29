include {
  path = find_in_parent_folders()
}

inputs = {
  function_name  = "ebs-snapshot-cleanup"
  retention_days = 30
  action          = "archive"

  alert_email = "ops@company.com"
  alert_phone = "+15551234567"
}