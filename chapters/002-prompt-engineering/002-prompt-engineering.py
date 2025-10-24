from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from dotenv import load_dotenv
load_dotenv()

model = init_chat_model("openai:gpt-4o-mini")

print("="*50)
print("STEP 1: Prompt Engineering Techniques")
print("="*50)

# ============ 1. ROLE PROMPTING ============
print("\n1. ROLE PROMPTING")
print("-" * 50)


# Role prompting: Give the AI a specific role to play
role_prompt = ChatPromptTemplate([
  ("system", "You are a senior Python developer with 10 years of experience. You provide concise, practical code examples."),
  ("user", "{question}")
])

# Create chain using LCEL (LangChain Expression Language) - modern syntax
chain = role_prompt | model


# Test it
response = chain.invoke({"question": "How do I read a CSV file in Python?"})
print(f"Question: How do I read a CSV file in Python?")
print(f"Response: {response.content}\n")
