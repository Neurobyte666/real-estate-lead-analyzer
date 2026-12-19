data "archive_file" "lambda_package" {
  type        = "zip"
  output_path = "${path.module}/lambda.zip"

  source {
    content  = file("${path.module}/../backend/analyzer.py")
    filename = "analyzer.py"
  }

  source {
    content  = file("${path.module}/../backend/lambda_function.py")
    filename = "lambda_function.py"
  }
}

resource "aws_lambda_function" "lead_analyzer" {
  function_name = "real-estate-lead-analyzer"

  filename         = data.archive_file.lambda_package.output_path
  source_code_hash = data.archive_file.lambda_package.output_base64sha256

  role    = aws_iam_role.lambda_role.arn
  handler = "lambda_function.lambda_handler"
  runtime = "python3.12"

  memory_size = 128
  timeout     = 10

  environment {
    variables = {
      TABLE_NAME = aws_dynamodb_table.leads.name
    }
  }

  depends_on = [
    aws_iam_role_policy.lambda_policy,
    aws_cloudwatch_log_group.lambda_logs
  ]

  tags = {
    Project     = "Real Estate Lead Analyzer"
    Environment = "Development"
    ManagedBy   = "Terraform"
  }
}