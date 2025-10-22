import os
from dotenv import load_dotenv


load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
if api_key:
    print("✓ Setup complete!")
    print("✓ OpenAI API key loaded successfully")
    print(f"✓ API key starts with: {api_key[:7]}...")
    print("✓ Ready to start using LangChain!")
else:
    print("✗ Error: OPENAI_API_KEY not found in .env file")
    print("Please add your API key to the .env file")



# ============================================
# STEP 2: Basic LLMs
# ============================================
from langchain_openai import OpenAI

# Initialize the LLM with temperature=0.9 (more creative)
# Temperature: 0 = predictable, 1 = very random/creative
# For creative tasks, use 0.7-0.9

llm = OpenAI(model="gpt-3.5-turbo-instruct", temperature=0.9)

# Ask the LLM a question
text = "Suggest a personalized workout routine for someone looking to improve cardiovascular endurance and prefers outdoor activities."
print("\n" + "="*50)
print("STEP 2: First LLM Call")
print("="*50)
print(f"Question: {text}\n")
print("Answer:")
# response = llm.invoke(text)
# print(response)




# ============================================
# STEP 3: Chains (PromptTemplate + LLMChain)
# ============================================

from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain

prompt = PromptTemplate(
    input_variables=["product"],
    template="what is a good name for a company that makes {product}?"
)

# Create a chain that combines the LLM and the prompt
chain = prompt | llm

print("\n" + "="*50)
print("STEP 3: Chains (Prompt + LLM)")
print("="*50)

# Run the chain with different inputs
product1 = "echo-friendly water bottles"
print(f"\n Product: {product1}")
print(f"Company name: {chain.invoke({'product': product1})}")


product2 = "smart home devices"
print(f"\n Product: {product2}")
print(f"Company name: {chain.invoke({'product': product2})}")



# ============================================
# STEP 4: Memory (Conversation History)
# ============================================

from langchain_openai import ChatOpenAI
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

# Use ChatOpenAI for conversations (better for chat than OpenAI)
chat_llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)

#store the chat history, we can also use a db in prod to store them permanently
store = {}

def get_session_history(session_id: str):
    "Get or create chat history for a sesssion"
    if session_id not in store:
        store[session_id] = InMemoryChatMessageHistory()
    return store[session_id]

# create prompt with history placeholder
prompt = ChatPromptTemplate.from_messages([
  ("system", "you are a helpful AI assistant. Have a natural conversation with the user."),
  MessagesPlaceholder(variable_name="history"),
  ('human', "{input}")
])

chain = prompt | chat_llm

conversation = RunnableWithMessageHistory(
  chain,
  get_session_history,
  input_messages_key="input",
  history_messages_key="history"
)

print("\n" + "="*50)
print("STEP 4: Memory (Conversation History)")
print("="*50)

# Have a multi-turn conversation (same session_id maintains history)

session_config = {"configurable" : {"session_id" : "my_session"}};
print("\n--- Question 1 ---")
response1 = conversation.invoke(
    {"input": "My name is Anik. What is 5+5?"},
    config=session_config
)
print(f"Answer: {response1.content}")


print("\n--- Question 2 ---")
response2 = conversation.invoke(
    {"input": "What is my name?"},
    config=session_config
)
print(f"Answer: {response2.content}")

print("\n--- Question 3 ---")
response3 = conversation.invoke(
    {"input": "What was the math question I asked you earlier?"},
    config=session_config
)
print(f"Answer: {response3.content}")

print("\n✓ The AI remembers everything from this session!")



