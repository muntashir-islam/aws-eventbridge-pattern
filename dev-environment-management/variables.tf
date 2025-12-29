variable "function_name" {}
variable "region" {}
variable "stop_hour_utc" {
  type    = number
  default = 20
}
variable "start_hour_utc" {
  type    = number
  default = 8
}
variable "alert_email" {}
variable "alert_phone" {}
variable "send_notification" {
  type    = string
  default = "true"
}
