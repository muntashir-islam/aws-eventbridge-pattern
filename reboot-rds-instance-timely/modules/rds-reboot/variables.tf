variable "function_name" {}
variable "region" {}
variable "rds_instances" {
  type = list(string)
}
variable "alert_email" {}
variable "alert_phone" {}
variable "send_notification" {
  type    = string
  default = "true"
}
