from flask import Flask, request, jsonify
from chatbot import get_response
from auth import generate_token

app = Flask(__name__)

@app.route("/login", methods=["POST"])
def login():
    username = request.json["username"]
    token = generate_token(username)
    return jsonify({"token": token})

@app.route("/chat", methods=["POST"])
def chat():
    message = request.json["message"]
    reply = get_response(message)
    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(debug=True)