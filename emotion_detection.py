import requests
import json

def emotion_detector(text_to_analyze):
    if not isinstance(text_to_analyze, str) or not text_to_analyze.strip():
        return {'label': None, 'score': None}
    
    url='https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    textobj = { "raw_document": {"text": text_to_analyze } }
    header = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    response = requests.post(url, json=textobj, headers=header)

    if response.status_code == 200:
        formatted_response = json.loads(response.text)
        return formatted_response