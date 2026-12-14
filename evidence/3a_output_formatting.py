"""Format Watson emotion scores."""
import requests

def emotion_detector(text_to_analyze):
    """Return five emotion scores and the dominant emotion."""
    url = "https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict"
    headers = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    response = requests.post(url, json={"raw_document": {"text": text_to_analyze}},
                             headers=headers, timeout=30)
    response.raise_for_status()
    scores = response.json()["emotionPredictions"][0]["emotion"]
    result = {key: scores[key] for key in ("anger", "disgust", "fear", "joy", "sadness")}
    result["dominant_emotion"] = max(result, key=result.get)
    return result
