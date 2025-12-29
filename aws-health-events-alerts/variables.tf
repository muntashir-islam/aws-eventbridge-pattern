variable "function_name" {}
variable "region" {}
variable "sns_topic_arn" {}
variable "slack_webhook_url" {}
variable "send_notification" {
  type    = string
  default = "true"
}
variable "alert_email" {}
variable "alert_phone" {}
