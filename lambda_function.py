import boto3
import os

def lambda_handler(event, context):
    pet_id = event["detail"]["pet_id"]
    name = event["detail"]["name"]
    type = event["detail"]["type"]

    ENDPOINT_URL = f"http://{os.environ['LOCALSTACK_HOSTNAME']}:4566"

    dynamodb_client = boto3.client('dynamodb', endpoint_url=ENDPOINT_URL)

    dynamodb_client.put_item(
        TableName="PetsCollection",
        Item={
            "pet_id": {
                "S": pet_id
            },
            "name": {
                "S": name
            },
            "type": {
                "S": type
            }
        }
    )

    return {
        "message": f"Saved! {event}",
    }