from langchain_community.llms import Ollama
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vector_db = FAISS.load_local(
    "faiss_index",
    embeddings,
    allow_dangerous_deserialization=True
)

llm = Ollama(
    model='mistral',
    temperature=0.3
)

def ask_question(question):
    docs = vector_db.similarity_search(question, k=3)

    context = "\n".join([docs.page_content for doc in docs])

    prompt = f"""
You are a AI assistant answering questions using only the context below.
If the answer is not present, say "I don't know".

context:
{context}

Question:
{question}

Answer:
"""
    
    response = llm.invoke(prompt)
    return response