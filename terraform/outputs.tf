output "api_url" {
  description = "Base URL of the HTTP API"
  value       = aws_apigatewayv2_api.lead_api.api_endpoint
}

output "cognito_user_pool_id" {
  description = "Amazon Cognito User Pool ID"
  value       = aws_cognito_user_pool.lead_users.id
}

output "cognito_client_id" {
  description = "Amazon Cognito App Client ID"
  value       = aws_cognito_user_pool_client.lead_client.id
}