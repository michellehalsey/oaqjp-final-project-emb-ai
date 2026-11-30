from flask import Flask, render_template, request
# Assuming the emotion_detector function is in this path
from EmotionDetection.emotion_detection import emotion_detector

app = Flask("Emotion Detector")

@app.route("/emotionDetector")
def sent_detector():
    # Get the text to analyze from the request
    text_to_analyze = request.args.get('textToAnalyze')
    
    # Pass the text to the emotion_detector function and store the response
    response = emotion_detector(text_to_analyze)
    
    # Check if dominant_emotion is None, which indicates invalid input
    if response['dominant_emotion'] is None:
        return "Invalid text! Please try again."
        
    # Format the response as requested by the customer
    formatted_response = (
        f"For the given statement, the system response is "
        f"'anger': {response['anger']}, 'disgust': {response['disgust']}, "
        f"'fear': {response['fear']}, 'joy': {response['joy']} and "
        f"'sadness': {response['sadness']}. The dominant emotion is {response['dominant_emotion']}."
    )
    return formatted_response

@app.route("/")
def render_index_page():
    # Renders the index.html file provided in the templates folder
    return render_template('index.html')

if __name__ == "__main__":
    # Runs the application on localhost:5000
    app.run(host="0.0.0.0", port=5000)
