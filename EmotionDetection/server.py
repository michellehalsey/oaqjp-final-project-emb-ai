from flask import Flask, render_template, request
from EmotionDetection.emotion_detection import emotion_detector

app = Flask(__name__)


@app.route("/")
def render_index_page():
    return render_template("index.html")


@app.route("/emotionDetector")
def sent_analyzer():
    text_to_analyze = request.args.get("textToAnalyze", "")
    result = emotion_detector(text_to_analyze)

    if result["dominant_emotion"] is None:
        return "Invalid text! Please try again!"

    return (
        "For the given statement, the system response is "
        "'anger': {}, 'disgust': {}, 'fear': {}, 'joy': {} and "
        "'sadness': {}. The dominant emotion is {}."
    ).format(
        result["anger"],
        result["disgust"],
        result["fear"],
        result["joy"],
        result["sadness"],
        result["dominant_emotion"],
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
