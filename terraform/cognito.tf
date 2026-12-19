resource "aws_cognito_user_pool" "lead_users" {
  name = "real-estate-lead-users"

  admin_create_user_config {
    allow_admin_create_user_only = true
  }

  password_policy {
    minimum_length    = 12
    require_lowercase = true
    require_uppercase = true
    require_numbers   = true
    require_symbols   = true
  }
}


resource "aws_cognito_user_pool_client" "lead_client" {
  name         = "real-estate-lead-client"
  user_pool_id = aws_cognito_user_pool.lead_users.id

  generate_secret = false

  explicit_auth_flows = [
    "ALLOW_USER_SRP_AUTH",
    "ALLOW_REFRESH_TOKEN_AUTH"
  ]

  prevent_user_existence_errors = "ENABLED"
}