""" The Flask application entry point for my Final Project.
"""
from flask import Flask, render_template, request
from EmotionDetection import emotion_detector

app = Flask("__name__")

@app.route("/emotionDetector")
def emote_analyzer():
    """Analyze text and return the detected emotion(s) and dominant emotion"""
    text_to_analyze = request.args.get("textToAnalyze")

    response = emotion_detector(text_to_analyze)

    if response["IsError"]:
        return response["Message"]

    return response["Response"][0]

@app.route("/")
def render_index_page():
    """Render the application's home page."""
    return render_template('index.html')

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
