from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain


llm = ChatOpenAI(
    temperature=0.3,
    model="gpt-3.5-turbo"
)


prompt = PromptTemplate(
    input_variables=["text"],
    template="""
    Summarize the following text clearly and concisely.
    Focus on the key ideas only.

    Text:
    {text}
    """
)


summarization_chain = LLMChain(
    llm=llm,
    prompt=prompt
)

def summarize_text(text):
    return summarization_chain.run(text=text)
