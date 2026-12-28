""""Final Project - Emotion Detector class by Jason Elder"""
import json
import requests

def emotion_detector(text_to_analyze):
    """"Return the detected emotion response from IBM watson against the supplied text_to_analyze"""
    if not isinstance(text_to_analyze, str) or not text_to_analyze.strip():
        return format_response("Invalid text! Please try again!", True, None, 400)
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
        emotions['dominant_emotion'] = max(emotions, key=emotions.get)
        output = format_response("Successfully analyzed the text", False, emotions, response.status_code)
    elif response.status_code == 400:
        #In theory this should only be hit for weird text instances, empty text shoudl be caught above
        output = format_response("Bad request", True, None, response.status_code)
    elif response.status_code == 500:
        output = format_response("An internal server error occurred", True, None, response.status_code)
    else:
        output = format_response("An error occurred", True, None, response.status_code)
    return output

def format_response(message, is_error, emotions=None,status_code=None):
    """Handle errors within the method. Not suitable for production, however 
    it should handle sufficiently for the project
    """
    if emotions is None:
        emotions = {}
    return {
        'IsError': is_error,
        'Message': message,
        'Response': [
            {
                'anger': emotions.get('anger'),
                'disgust': emotions.get('disgust'),
                'fear': emotions.get('fear'),
                'joy': emotions.get('joy'),
                'sadness': emotions.get('sadness'),
                'dominant_emotion': emotions.get('dominant_emotion')
            }
        ],
        'StatusCode': status_code
    }
