import boto3
from boto3.dynamodb.conditions import Attr
from datetime import datetime

dynamodb = boto3.resource('dynamodb', region_name='ap-south-1')
table = dynamodb.Table('urls')

def init_db():
    print("DynamoDB ready!")

def save_url(short_code, long_url, user_id=None):
    item = {
        'short_code': short_code,
        'long_url': long_url,
        'click_count': 0,
        'created_at': datetime.utcnow().isoformat()
    }
    if user_id:
        item['user_id'] = user_id
    table.put_item(Item=item)

def get_url(short_code):
    response = table.get_item(Key={'short_code': short_code})
    item = response.get('Item')
    return item['long_url'] if item else None

def increment_clicks(short_code):
    table.update_item(
        Key={'short_code': short_code},
        UpdateExpression='SET click_count = click_count + :val',
        ExpressionAttributeValues={':val': 1}
    )

def get_stats(short_code):
    response = table.get_item(Key={'short_code': short_code})
    item = response.get('Item')
    if not item:
        return None
    return {
        'short_code': item['short_code'],
        'long_url': item['long_url'],
        'click_count': int(item.get('click_count', 0)),
        'created_at': item.get('created_at', '')
    }

def delete_url(short_code):
    response = table.delete_item(
        Key={'short_code': short_code},
        ReturnValues='ALL_OLD'
    )
    return 'Attributes' in response

def get_user_urls(user_id):
    response = table.scan(
        FilterExpression=Attr('user_id').eq(user_id)
    )
    items = response.get('Items', [])
    return [
        {
            'short_code': item['short_code'],
            'long_url': item['long_url'],
            'short_url': f"https://irk8ymib9j.execute-api.ap-south-1.amazonaws.com/{item['short_code']}",
            'click_count': int(item.get('click_count', 0)),
            'created_at': item.get('created_at', '')
        }
        for item in items
    ]