from fastapi import FastAPI, UploadFile, File
import shutil
from rag import create_vectorstore, load_vectorstore, get_qa_chain

app = FastAPI()

vectorstore = None
qa_chain = None

@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    global vectorstore, qa_chain

    file_path = f"data/{file.filename}"
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    vectorstore = create_vectorstore(file_path)
    qa_chain = get_qa_chain(vectorstore)

    return {"message": "PDF processed successfully"}


@app.get("/chat")
def chat(query: str):
    global qa_chain

    if not qa_chain:
        return {"error": "Upload PDF first"}

    response = qa_chain({"query": query})

    return {
        "answer": response["result"],
        "sources": [doc.metadata for doc in response["source_documents"]]
    }
