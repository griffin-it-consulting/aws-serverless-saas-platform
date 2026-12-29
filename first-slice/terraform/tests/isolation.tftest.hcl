mock_provider "aws" {
  mock_resource "aws_dynamodb_table" {
    defaults = { arn = "arn:aws:dynamodb:us-east-1:111122223333:table/saas-first-slice" }
  }
  mock_resource "aws_iam_role" {
    defaults = { arn = "arn:aws:iam::111122223333:role/mock" }
  }
  mock_resource "aws_cloudwatch_log_group" {
    defaults = { arn = "arn:aws:logs:us-east-1:111122223333:log-group:mock" }
  }
  mock_resource "aws_apigatewayv2_api" {
    defaults = { execution_arn = "arn:aws:execute-api:us-east-1:111122223333:mock" }
  }
  mock_resource "aws_lambda_function" {
    defaults = {
      arn        = "arn:aws:lambda:us-east-1:111122223333:function:mock"
      invoke_arn = "arn:aws:apigateway:us-east-1:lambda:path/2015-03-31/functions/arn:aws:lambda:us-east-1:111122223333:function:mock/invocations"
    }
  }
}

variables {
  account_id = "111122223333"
}

run "tenant_isolation" {
  command = apply

  assert {
    condition     = jsondecode(aws_iam_role_policy.data.policy).Statement[0].Condition["ForAllValues:StringEquals"]["dynamodb:LeadingKeys"] == ["TENANT#$${aws:PrincipalTag/tenant_id}"]
    error_message = "Tenant data must be limited to the partition of the session tag."
  }
  assert {
    condition     = toset(jsondecode(aws_iam_role_policy.data.policy).Statement[0].Action) == toset(["dynamodb:GetItem", "dynamodb:PutItem", "dynamodb:Query"])
    error_message = "Scan, delete and wildcard actions are not allowed."
  }
  assert {
    condition     = jsondecode(aws_iam_role_policy.data.policy).Statement[0].Condition.Null["dynamodb:LeadingKeys"] == "false" && jsondecode(aws_iam_role_policy.api.policy).Statement[0].Condition.Null["dynamodb:LeadingKeys"] == "false"
    error_message = "ForAllValues is true when the key is missing. The Null condition closes that gap."
  }
  assert {
    condition     = jsondecode(aws_iam_role_policy.api.policy).Statement[0].Action == "dynamodb:GetItem" && jsondecode(aws_iam_role_policy.api.policy).Statement[0].Condition["ForAllValues:StringLike"]["dynamodb:LeadingKeys"] == ["USER#*"]
    error_message = "The function itself may only read memberships."
  }
  assert {
    condition     = jsondecode(aws_iam_role.data.assume_role_policy).Statement[0].Condition.ArnEquals["aws:PrincipalArn"] == "arn:aws:iam::111122223333:role/${aws_iam_role.api.name}"
    error_message = "Only the API function may request tenant credentials."
  }
}

run "public_surface" {
  command = apply

  assert {
    condition     = length(aws_apigatewayv2_route.api) == 3 && alltrue([for route in aws_apigatewayv2_route.api : route.authorization_type == "JWT"])
    error_message = "Every route needs a validated token."
  }
  assert {
    condition     = aws_cognito_user_pool.users.admin_create_user_config[0].allow_admin_create_user_only && aws_dynamodb_table.data.deletion_protection_enabled
    error_message = "Self-registration stays closed and data stays protected."
  }
}

run "wrong_account_format" {
  command = plan
  variables {
    account_id = "123"
  }
  expect_failures = [var.account_id]
}
