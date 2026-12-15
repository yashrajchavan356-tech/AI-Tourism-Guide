import json
import boto3
import os
import base64
from google import genai

# Initialize AWS clients
s3 = boto3.client('s3')
dynamodb = boto3.resource('dynamodb')
polly = boto3.client('polly')
rekognition = boto3.client('rekognition')

# Initialize Google GenAI Client using the environment variable
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

table_logs = dynamodb.Table('TourismLogs')

def lambda_handler(event, context):
    try:
        # Parse incoming payload from API Gateway
        body = json.loads(event.get('body', '{}'))
        user_message = body.get('message', '')
        user_id = body.get('userId', 'default_tourist')
        image_base64 = body.get('imageBase64', None)
        
        response_text = ""
        audio_file_url = ""
        bucket_name = os.environ.get("BUCKET_NAME")

        # 1. Handle Image Analysis via Amazon Rekognition (if image provided)
        landmark_info = ""
        if image_base64:
            image_bytes = base64.b64decode(image_base64)
            rek_response = rekognition.detect_labels(
                Image={'Bytes': image_bytes},
                MaxLabels=5,
                MinConfidence=75
            )
            labels = [label['Name'] for label in rek_response['Labels']]
            landmark_info = f" Detected visual elements in photo: {', '.join(labels)}."

        # 2. Construct Prompt for Google Gemini 2.5 Flash
        system_instruction = (
            "You are an expert AI Local Tourism Guide. Provide engaging, structured travel recommendations "
            "including historical significance, distance, best time to visit, entry fees, and local food recommendations."
        )
        full_prompt = f"{system_instruction}\n\nTourist Query: {user_message} {landmark_info}"

        gemini_response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=full_prompt
        )
        response_text = gemini_response.text

        # 3. Generate Audio Response via Amazon Polly (Text-to-Speech)
        polly_snippet = response_text[:350] 
        polly_response = polly.synthesize_speech(
            Text=polly_snippet,
            OutputFormat='mp3',
            VoiceId='Aditi'
        )
        
        audio_key = f"audio/{user_id}_{context.aws_request_id}.mp3"
        if 'AudioStream' in polly_response:
            s3.put_object(
                Bucket=bucket_name,
                Key=audio_key,
                Body=polly_response['AudioStream'].read(),
                ContentType='audio/mpeg'
            )
            audio_file_url = s3.generate_presigned_url(
                'get_object', 
                Params={'Bucket': bucket_name, 'Key': audio_key}, 
                ExpiresIn=3600
            )

        # 4. Log interaction into DynamoDB TourismLogs table
        table_logs.put_item(
            Item={
                'LogId': context.aws_request_id,
                'Timestamp': int(os.environ.get('AWS_LAMBDA_FUNCTION_VERSION', '1')),
                'UserId': user_id,
                'Query': user_message,
                'Response': response_text
            }
        )

        return {
            'statusCode': 200,
            'headers': {'Content-Type': 'application/json'},
            'body': json.dumps({
                'status': 'success',
                'reply': response_text,
                'audioUrl': audio_file_url
            })
        }

    except Exception as e:
        print(f"Error processing request: {str(e)}")
        return {
            'statusCode': 500,
            'body': json.dumps({'status': 'error', 'message': str(e)})
        }