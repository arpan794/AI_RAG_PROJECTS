from flask import Flask, request, jsonify
from llm_chain_memory import chat

app = Flask(__name__)

@app.route("/chat", methods=["POST"])
def chatbot():
    data = request.get_json()

    if not data or "message" not in data:
        return jsonify({"error": "Message is required"}), 400

    user_message = data["message"].strip()

    if not user_message:
        return jsonify({"error": "Empty message"}), 400

    bot_reply = chat(user_message)

    return jsonify({
        "reply": bot_reply
    })

if __name__ == "__main__":
    app.run(debug=True)
