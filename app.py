from flask import Flask, render_template, request
import json
from nltk.tokenize import word_tokenize

app = Flask(__name__)

# Load data
with open('data.json') as f:
    data = json.load(f)

def preprocess(text):
    return word_tokenize(text.lower())

def chatbot_response(msg):
    tokens = preprocess(msg)

    if any(word in tokens for word in ["hi", "hello", "hey"]):
        return "Hello! How can I help you?"

    if "doctor" in tokens:
        return "\n".join([f"{d['name']} - {d['department']} ({d['time']})" for d in data["doctors"]])

    if "appointment" in tokens:
        return "Please tell the department to book appointment."

    if "fee" in tokens or "cost" in tokens:
        return data["faq"]["fees"]

    if "time" in tokens:
        return data["faq"]["timing"]

    return "Sorry, I didn't understand."

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def get_bot_response():
    userText = request.form["msg"]
    return chatbot_response(userText)

if __name__ == "__main__":
    app.run(debug=True)