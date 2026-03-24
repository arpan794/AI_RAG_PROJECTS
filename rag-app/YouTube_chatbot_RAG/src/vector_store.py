from langchain_community.vectorstores import Chroma


def create_vector_store(chunks, embeddings):
    vectorstore = Chroma.from_documents(chunks, embeddings)
    return vectorstore


# Persisting the vector store to disk

# def create_vector_store(chunks, embeddings):
#     vector_store = Chroma.from_documents(
#         documents=chunks,
#         embedding=embeddings,
#         persist_directory="./chroma_db"
#     )
#     vector_store.persist()
#     return vector_store


# def load_vector_store(embeddings):
#     return Chroma(
#         persist_directory="./chroma_db",
#         embedding_function=embeddings
#     )