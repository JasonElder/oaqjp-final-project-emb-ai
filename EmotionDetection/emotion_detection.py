""""Final Project - Emotion Detector class by Jason Elder"""
import json
import requests

def emotion_detector(text_to_analyze):
    """"Return the detected emotion response from IBM watson against the supplied text_to_analyze"""
    if not isinstance(text_to_analyze, str) or not text_to_analyze.strip():
        return error_response("No text to analyze was supplied")
    #reformat URL to multiple lines to stay within pylints 100 character line limit
    url=(
        'https://sn-watson-emotion.labs.skills.network/'
        'v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    )
    textobj = { "raw_document": {"text": text_to_analyze } }
    header = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    response = requests.post(url, json=textobj, headers=header,timeout=20)

    if response.status_code == 200:
        formatted_response = json.loads(response.text)
        emotions = formatted_response['emotionPredictions'][0]['emotion']
        anger_score = emotions['anger']
        disgust_score = emotions['disgust']
        fear_score = emotions['fear']
        joy_score = emotions['joy']
        sadness_score = emotions['sadness']
        dominant_emotion = max(emotions, key=emotions.get)
        output = {
            'IsError': False,
            'Message': 'Successfully analyzed the text',
            'Response': [
                {
                    'anger': anger_score,
                    'disgust': disgust_score,
                    'fear': fear_score,
                    'joy': joy_score,
                    'sadness': sadness_score,
                    'dominant_emotion': dominant_emotion
                }
            ],
            'StatusCode': 200
        }
    elif response.status_code == 500:
        output = error_response("An internal server error occurred", response.status_code)
    else:
        output = error_response("An error occurred", response.status_code)
    return output

def error_response(error_message, status_code=None):
    """Handle errors within the method. Not suitable for production, however 
    it should handle sufficiently for the project
    """
    return {
        'IsError': True,
        'Message': error_message,
        'Response': [
            {
                'anger': None,
                'disgust': None,
                'fear': None,
                'joy': None,
                'sadness': None,
                'dominant_emotion': None
            }
        ],
        'StatusCode': status_code
    }
