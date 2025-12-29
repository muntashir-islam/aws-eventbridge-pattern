resource "aws_cloudwatch_event_rule" "rds_reboot" {
  name                = "rds-reboot-schedule"
  schedule_expression = var.schedule_expression # e.g., "cron(0 5 * * ? *)" → 5 AM UTC
}

resource "aws_cloudwatch_event_target" "lambda" {
  rule      = aws_cloudwatch_event_rule.rds_reboot.name
  target_id = "rds-reboot"
  arn       = var.lambda_arn
}

resource "aws_lambda_permission" "allow_eventbridge" {
  statement_id  = "AllowEventBridgeInvoke"
  action        = "lambda:InvokeFunction"
  function_name = var.lambda_arn
  principal     = "events.amazonaws.com"
  source_arn    = aws_cloudwatch_event_rule.rds_reboot.arn
}