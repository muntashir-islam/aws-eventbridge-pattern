output "lambda_arn" {
  value = aws_lambda_function.this.arn
}

output "sns_topic_arn" {
  value = aws_sns_topic.alerts.arn
}
