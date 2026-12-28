from flask import Flask, jsonify, render_template, request

from chatbot import clean_text, get_reply

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    message = clean_text(str(data.get("message", "")))
    return jsonify(reply=get_reply(message))


if __name__ == "__main__":
    app.run(debug=True)
