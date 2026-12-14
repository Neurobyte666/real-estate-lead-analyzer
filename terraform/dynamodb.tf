resource "aws_dynamodb_table" "leads" {
  name         = "real-estate-leads"
  billing_mode = "PAY_PER_REQUEST"
  hash_key     = "lead_id"

  attribute {
    name = "lead_id"
    type = "S"
  }

  tags = {
    Project     = "Real Estate Lead Analyzer"
    Environment = "Development"
    ManagedBy   = "Terraform"
  }
}