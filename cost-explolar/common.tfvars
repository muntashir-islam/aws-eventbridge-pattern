function_name        = "daily-cost-report"
region               = "us-east-1"
sender_email         = "billing@mycompany.com"
recipient_email      = "team@mycompany.com"
send_notification    = "true"
schedule_expression  = "cron(0 8 * * ? *)"  # daily 8 AM UTC
