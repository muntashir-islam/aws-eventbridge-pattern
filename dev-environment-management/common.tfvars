# Lambda configuration
function_name      = "dev-env-scheduler"
region             = "us-east-1"

# Stop/Start schedule in UTC
stop_hour_utc      = 20      # 8 PM UTC → stop dev environments
start_hour_utc     = 8       # 8 AM UTC → start dev environments

# Notification configuration
alert_email        = "ops@company.com"
alert_phone        = "+15551234567"
send_notification  = "true"
