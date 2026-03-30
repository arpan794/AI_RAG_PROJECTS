# Local LLM Text Summarizer (Ollama)

AI text summarizer using LangChain + Ollama (no cloud, no API keys).

## Setup
1. Install Ollama
2. Run: ollama pull mistral
3. pip install -r requirements.txt

## Run
python app.py

## API
POST /summarize
{
  "text": "long text here"
}



#--------------------------------------------------

# LangChain AI Text Summarizer

AI-powered text summarization using LangChain + Flask.

## Setup
pip install -r requirements.txt
set OPENAI_API_KEY=your_key   # Windows
export OPENAI_API_KEY=your_key # Mac/Linux

## Run
python app.py

## API
POST /summarize
{
  "text": "long text here"
}
