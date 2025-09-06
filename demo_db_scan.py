import boto3

ENDPOINT_URL = "http://localhost:4566"

dynamodb_client = boto3.client(
    'dynamodb', 
    endpoint_url=ENDPOINT_URL, 
    region_name='ap-southeast-1',
    aws_access_key_id='mock',
    aws_secret_access_key='mock'
)
response = dynamodb_client.scan(
	TableName="PetsCollection",
)

print(response["Items"]) 