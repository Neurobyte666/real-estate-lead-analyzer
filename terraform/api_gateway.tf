resource "aws_apigatewayv2_api" "lead_api" {
  name          = "real-estate-lead-api"
  protocol_type = "HTTP"
}


resource "aws_apigatewayv2_integration" "lambda_integration" {
  api_id                 = aws_apigatewayv2_api.lead_api.id
  integration_type       = "AWS_PROXY"
  integration_uri        = aws_lambda_function.lead_analyzer.invoke_arn
  integration_method     = "POST"
  payload_format_version = "2.0"
}

resource "aws_lambda_permission" "api_gateway" {
  statement_id  = "AllowAPIGatewayInvoke"
  action        = "lambda:InvokeFunction"
  function_name = aws_lambda_function.lead_analyzer.function_name
  principal     = "apigateway.amazonaws.com"

  source_arn = "${aws_apigatewayv2_api.lead_api.execution_arn}/*/POST/analyze"
}


resource "aws_apigatewayv2_authorizer" "cognito" {
  api_id           = aws_apigatewayv2_api.lead_api.id
  name             = "cognito-authorizer"
  authorizer_type  = "JWT"
  identity_sources = ["$request.header.Authorization"]

  jwt_configuration {
    audience = [aws_cognito_user_pool_client.lead_client.id]
    issuer   = "https://${aws_cognito_user_pool.lead_users.endpoint}"
  }
}

resource "aws_apigatewayv2_route" "analyze" {
  api_id    = aws_apigatewayv2_api.lead_api.id
  route_key = "POST /analyze"

  target = "integrations/${aws_apigatewayv2_integration.lambda_integration.id}"

  authorization_type = "JWT"
  authorizer_id      = aws_apigatewayv2_authorizer.cognito.id

  authorization_scopes = ["aws.cognito.signin.user.admin"]
}


resource "aws_apigatewayv2_stage" "default" {
  api_id      = aws_apigatewayv2_api.lead_api.id
  name        = "$default"
  auto_deploy = true

  default_route_settings {
    throttling_burst_limit = 10
    throttling_rate_limit  = 5
  }
}