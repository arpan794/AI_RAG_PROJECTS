from langchain_community.llms import Ollama
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain

llm = Ollama(
    model="mistral",
    temperature=0.3
)

prompt = PromptTemplate(
    input_variables=["text"],
    template="""
    Summarize the following text clearly and concisely.
    Focus only on key points.

    Text:
    {text}
    """
)

summarization_chain = LLMChain(
    llm=llm,
    prompt=prompt
)

def summarizer_text(text):
    return summarization_chain.run(text=text)