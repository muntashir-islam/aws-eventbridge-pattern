variable "function_name" {}
variable "region" {}
variable "required_tags" {
  type = list(string)
  default = ["Owner", "Env"]
}
variable "config_rule_name" {}
variable "alert_email" {}
variable "alert_phone" {}
variable "auto_tag" {
  type    = string
  default = "false"
}
variable "send_notification" {
  type    = string
  default = "true"
}
