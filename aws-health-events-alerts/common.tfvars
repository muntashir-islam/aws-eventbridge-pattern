# Lambda configuration
function_name       = "aws-health-alert-lambda"
region              = "us-east-1"

# SNS for alerts
sns_topic_arn       = ""                   # Optional: leave blank to use the SNS resource created in Terraform
alert_email         = "ops-team@company.com"
alert_phone         = "+15551234567"

# Slack Webhook URL (optional)
slack_webhook_url   = "https://hooks.slack.com/services/T00000000/B00000000/XXXXXXXXXXXXXXXXXX"

# Enable notifications
send_notification   = "true"
