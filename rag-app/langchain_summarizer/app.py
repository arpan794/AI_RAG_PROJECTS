from flask import Flask, request, jsonify
from llm_chain_local_llm import summarize_text

app = Flask(__name__)

@app.route("/summarize", methods=["POST"])
def summarize():
    data = request.get_json()

    if not data or "text" not in data:
        return jsonify({"error":"Text is required"}), 400

    text = data["text"].strip()

    if len(text) < 50:
        return jsonify({"error":"Text too short to summarize"}), 400

    summary = summarize_text(text)

    return jsonify({
        "summary": summary
    })

    if __name__ == __main__:
        app.run(debug=True)