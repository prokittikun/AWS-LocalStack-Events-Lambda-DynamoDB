provider "aws" {
  skip_credentials_validation = true
  skip_metadata_api_check     = true
  skip_requesting_account_id  = true
  access_key                  = "mock"
  secret_key                  = "mock"
  region                      = "ap-southeast-1"
  endpoints {
    eventbridge = "http://localhost:4566"
    lambda      = "http://localhost:4566"
    dynamodb    = "http://localhost:4566"
  }
}

resource "aws_cloudwatch_event_bus" "pets_event_bus" {
  name = "pets-event-bus"
}

resource "aws_cloudwatch_event_rule" "pet_added_rule" {
  name           = "pet-added"
  event_bus_name = aws_cloudwatch_event_bus.pets_event_bus.name
  event_pattern  = jsonencode({ "detail-type" : ["PET_ADDED"] })
  state          = "ENABLED"
}

resource "aws_cloudwatch_event_target" "pet_added_target" {
  arn            = aws_lambda_function.transform_lambda.arn
  rule           = aws_cloudwatch_event_rule.pet_added_rule.name
  event_bus_name = aws_cloudwatch_event_bus.pets_event_bus.name
}

resource "aws_dynamodb_table" "pet-collection" {
  name         = "PetsCollection"
  hash_key     = "pet_id"
  billing_mode = "PAY_PER_REQUEST"

  attribute {
    name = "pet_id"
    type = "S"
  }
}

resource "aws_lambda_function" "transform_lambda" {
  filename      = "lambda-layer-localstack.zip"
  function_name = "transform_data"
  handler       = "lambda_function.lambda_handler"
  role          = "arn:aws:iam::000000000000:role/lambda-role"

  source_code_hash = filebase64sha256("lambda-layer-localstack.zip")

  runtime = "python3.8"
}