import os
from dotenv import load_dotenv
from ingest import ingest_video
from embeddings import get_embeddings
from vector_store import create_vector_store
from chain import create_chain
from retriever import get_retriever


load_dotenv()

HF_TOKEN = os.getenv("HF_TOKEN")

def main():

    video_id = input("Enter YouTube video ID: ")

    chunks = ingest_video(video_id)
    if not chunks:
        return
    
    embeddings = get_embeddings()

    vector_store = create_vector_store(chunks, embeddings)
    
    retriever = get_retriever(vector_store)

    # retrieved_docs = retriever.invoke(query)

    #context_text = "\n\n".join([doc.page_content for doc in retrieved_docs])

    qa_chain = create_chain(retriever)

    while True:
        question = input("\nAsk a question (type 'exit' to quit): ")
        if question.lower() == "exit":
            break
        
        answer = qa_chain.invoke(question)
        print("\nAnswer:", answer)


if __name__ == "__main__":
    main()



