from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel, RunnablePassthrough, RunnableLambda
from langchain_huggingface import HuggingFaceEndpoint
from langchain_core.prompts import PromptTemplate

load_dotenv()

def create_chain(retriever):

    llm = HuggingFaceEndpoint(
    repo_id="tiiuae/falcon-7b-instruct",  
    task="text-generation",
    )

    parallel_chain = RunnableParallel({
        'context': retriever | RunnableLambda(lambda docs: "\n\n".join([doc.page_content for doc in docs])),
        'question': RunnablePassthrough()
    })

    prompt = PromptTemplate(
    template="""
    You are a helpful assistant.
    Answer only from the provided transcript context.
    If the answer is not present in the context, say "I don't know".

    {context}
    Question: {question}
    """,
    input_variables=["context", "question"]
    )

    parser = StrOutputParser()

    final_chain = parallel_chain | prompt | llm | parser
    
    return final_chain
