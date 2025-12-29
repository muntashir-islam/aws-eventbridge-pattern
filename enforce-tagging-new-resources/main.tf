provider "aws" {
  region = var.region
}
#AWS Config rule i
resource "aws_config_config_rule" "required_tags" {
  name        = "required-tags-rule"
  description = "Ensure all resources have required tags"

  source {
    owner             = "AWS"
    source_identifier = "REQUIRED_TAGS"
  }

  input_parameters = jsonencode({
    tag1Key = "Owner"
    tag2Key = "Env"
  })

  # Optional: limit to specific resources
  scope {
    compliance_resource_types = [
      "AWS::EC2::Instance",
      "AWS::RDS::DBInstance"
    ]
  }
}

data "archive_file" "lambda" {
  type        = "zip"
  source_dir  = "${path.module}/lambda"
  output_path = "${path.module}/lambda.zip"
}

############################
# SNS Topic for Alerts
############################
resource "aws_sns_topic" "alerts" {
  name = "tagging-alerts"
}

resource "aws_sns_topic_subscription" "email" {
  topic_arn = aws_sns_topic.alerts.arn
  protocol  = "email"
  endpoint  = var.alert_email
}

resource "aws_sns_topic_subscription" "sms" {
  topic_arn = aws_sns_topic.alerts.arn
  protocol  = "sms"
  endpoint  = var.alert_phone
}

############################
# IAM Role for Lambda
############################
resource "aws_iam_role" "lambda_role" {
  name = "${var.function_name}-role"

  assume_role_policy = jsonencode({
    Version = "2012-10-17",
    Statement = [{
      Effect = "Allow"
      Principal = { Service = "lambda.amazonaws.com" }
      Action = "sts:AssumeRole"
    }]
  })
}

resource "aws_iam_role_policy" "lambda_policy" {
  role = aws_iam_role.lambda_role.id
  policy = jsonencode({
    Version = "2012-10-17",
    Statement = [
      {
        Effect   = "Allow",
        Action   = [
          "logs:CreateLogGroup",
          "logs:CreateLogStream",
          "logs:PutLogEvents",
          "sns:Publish",
          "ec2:CreateTags",
          "rds:AddTagsToResource"
        ],
        Resource = "*"
      }
    ]
  })
}

############################
# Lambda Function
############################
resource "aws_lambda_function" "this" {
  function_name = var.function_name
  handler       = "handler.handler"
  runtime       = "python3.11"
  filename         = data.archive_file.lambda.output_path
  source_code_hash = data.archive_file.lambda.output_base64sha256
  role             = aws_iam_role.lambda_role.arn
  timeout          = 120

  environment {
    variables = {
      SNS_TOPIC_ARN     = aws_sns_topic.alerts.arn
      REQUIRED_TAGS     = join(",", var.required_tags)
      AUTO_TAG          = var.auto_tag
      SEND_NOTIFICATION = var.send_notification
    }
  }
}

############################
# EventBridge Rule (AWS Config Compliance Change)
############################
resource "aws_cloudwatch_event_rule" "config_noncompliance" {
  name = "resource-tagging-noncompliance"

  event_pattern = jsonencode({
    source = ["aws.config"]
    "detail-type" = ["Config Rules Compliance Change"]
    detail = {
      "complianceType" = ["NON_COMPLIANT"]
      "configRuleName" = [var.config_rule_name]
    }
  })
}

resource "aws_cloudwatch_event_target" "lambda" {
  rule      = aws_cloudwatch_event_rule.config_noncompliance.name
  target_id = "tagging-lambda"
  arn       = aws_lambda_function.this.arn
}

resource "aws_lambda_permission" "allow_eventbridge" {
  statement_id  = "AllowEventBridgeInvoke"
  action        = "lambda:InvokeFunction"
  function_name = aws_lambda_function.this.function_name
  principal     = "events.amazonaws.com"
  source_arn    = aws_cloudwatch_event_rule.config_noncompliance.arn
}
