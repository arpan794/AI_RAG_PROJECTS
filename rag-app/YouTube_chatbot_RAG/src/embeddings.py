import os
from langchain_huggingface import  HuggingFaceEndpointEmbeddings
from dotenv import load_dotenv

load_dotenv()

def get_embeddings():
    embeddings = HuggingFaceEndpointEmbeddings(
    huggingfacehub_api_token=os.getenv("HF_TOKEN"),
    model="BAAI/bge-small-en-v1.5"
  )
    return embeddings
