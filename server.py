"""Flask web interface for the emotion detection application."""
from flask import Flask, render_template, request
from requests.exceptions import RequestException
from EmotionDetection import emotion_detector

app = Flask(__name__)

@app.route("/emotionDetector")
def detect_emotion():
    """Analyze text from the browser and display the results."""
    text = request.args.get("textToAnalyze", "")
    try:
        result = emotion_detector(text)
    except RequestException:
        return "Emotion service unavailable. Please try again!"
    if result["dominant_emotion"] is None:
        return "Invalid text! Please try again!"
    scores = ", ".join(f"'{key}': {result[key]}" for key in
                       ("anger", "disgust", "fear", "joy", "sadness"))
    return (f"For the given statement, the system response is {scores}. "
            f"The dominant emotion is {result['dominant_emotion']}.")

@app.route("/")
def render_index_page():
    """Render the provided project interface."""
    return render_template("index.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
