from langchain_community.llms import Ollama
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from langchain.memory import ConversationBufferMemory

#Load Local LLM
llm = Ollama(
    model="mistral",   # or llama3
    temperature=0.4
)

# Conversation Memory
memory = ConversationBufferMemory(
    memory_key="chat_history",
    return_messages=True
)

# Prompt with Memory
prompt = PromptTemplate(
    input_variables=["chat_history", "human_input"],
    template="""
You are a helpful AI assistant.

Conversation so far:
{chat_history}

Human: {human_input}
AI:
"""
)

# Create Chain
chat_chain = LLMChain(
    llm=llm,
    prompt=prompt,
    memory=memory
)

def chat(user_input):
    response = chat_chain.run(human_input=user_input)
    return response
