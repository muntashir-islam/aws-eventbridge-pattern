# Lambda configuration
function_name       = "resource-tagging-enforcer"
region              = "us-east-1"

# Required tags
required_tags       = ["Owner", "Env"]

# AWS Config rule name
config_rule_name    = "required-tags-rule"

# SNS notifications
alert_email         = "ops-team@company.com"
alert_phone         = "+15551234567"

# Lambda behavior
auto_tag            = "true"      # Automatically add missing tags if true
send_notification   = "true"      # Send SNS/email alerts
