variable "function_name" {}
variable "region" {}
variable "sender_email" {}      # SES verified email
variable "recipient_email" {}   # Recipient email
variable "send_notification" {
  type    = string
  default = "true"
}
variable "schedule_expression" {} # EventBridge cron
