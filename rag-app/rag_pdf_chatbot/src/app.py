from flask import Flask, request, jsonify, render_template
from rag_engine import ask_question

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json()

    if not data or "question" not in data:
        return jsonify({"error": "No question provided"}), 400
    
    answer = ask_question(data["question"])

    return jsonify({
        "answer": answer
    })

if __name__ == "__main__":
    app.run(debug=True)