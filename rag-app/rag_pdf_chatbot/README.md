# RAG PDF Chatbot (Local LLM)

Chat with your PDFs using RAG architecture.

## Setup
1. Install Ollama
2. Pull model:
   ollama pull mistral
3. Install dependencies:
   pip install -r requirements.txt

## Ingest PDF
python ingest.py

## Run
ollama serve
python app.py

## API
POST /ask
{
  "question": "What is this document about?"
}


🧪 HOW TO RUN EVERYTHING
1️⃣ Ingest PDF
python ingest.py

2️⃣ Start Ollama
ollama serve

3️⃣ Run Flask App
python app.py

4️⃣ Open Browser

👉 http://127.0.0.1:5000