resource "aws_cloudwatch_log_group" "lambda_logs" {
  name              = "/aws/lambda/real-estate-lead-analyzer"
  retention_in_days = 7

  tags = {
    Project     = "Real Estate Lead Analyzer"
    Environment = "Development"
    ManagedBy   = "Terraform"
  }
}