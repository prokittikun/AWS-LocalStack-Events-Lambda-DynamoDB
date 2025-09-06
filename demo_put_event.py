import boto3
import json
from datetime import datetime

ENDPOINT_URL = "http://localhost:4566"
event_client = boto3.client(
    'events', 
    endpoint_url=ENDPOINT_URL,
    region_name='ap-southeast-1',
    aws_access_key_id='mock',
    aws_secret_access_key='mock'
)

current_date = datetime.now().day
current_month = datetime.now().month
current_year = datetime.now().year

response = event_client.put_events(
    Entries=[
        {
            'Time': datetime(current_year, current_month, current_date),
            'Source': 'another-service',
            'Resources': [],
            'DetailType': 'PET_ADDED',
            'Detail': json.dumps(
                {
                    "pet_id": "0001",
                    "name": "Mumu",
                    "type": "Doggo"
                }
            ),
            'EventBusName': "pets-event-bus",
            'TraceHeader': 'string'
        },
    ]
)

print("Event sent successfully!")
print("Response:", json.dumps(response, indent=2, default=str))