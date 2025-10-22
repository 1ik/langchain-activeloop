"""
💻 Coding Challenge: Build a Personal AI Assistant

GOAL:
Build a conversational AI assistant that can:
1. Remember your preferences (using memory)
2. Generate personalized recommendations (using chains)
3. Handle conversation sessions

REQUIREMENTS:
- Use ChatOpenAI with temperature=0.7 for creative suggestions
- Use RunnableWithMessageHistory for memory
- Use ChatPromptTemplate with system message
- Test with at least 3 conversation turns

EXAMPLE CONVERSATION:
User: "My name is Anik and I love photography"
AI: "Nice to meet you Anik! Photography is a wonderful hobby..."
User: "What activity should I do this weekend?"
AI: "Based on your love for photography, I suggest..." [personalized suggestion]
User: "What's my name again?"
AI: "Your name is Anik."

CHALLENGE LEVELS:
- Level 1 (Basic): Get conversation working with memory
- Level 2 (Medium): Add personalized activity suggestions
- Level 3 (Hard): Support multiple users with different session IDs

HINTS:
- Similar setup to Step 4 (Memory) in the main file
- System message should tell AI to remember preferences and give personalized suggestions
- Use session_id in config to maintain conversation history

YOUR CODE BELOW:
"""

import os
from dotenv import load_dotenv

# Load environment variables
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


# TODO: Import necessary modules
from langchain_openai import ChatOpenAI
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder


# TODO: Create ChatOpenAI with temperature=0.7
chat_llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0.7)


# TODO: Create store for chat histories
store = {}

def get_session_history(session_id: str) :
  """gets or creates chat history the session"""
  if session_id not in store:
    store[session_id] = InMemoryChatMessageHistory()
  return store[session_id]

# TODO: Create prompt template with system message
# The system message should instruct the AI to:
# - Remember user's name and preferences
# - Give personalized suggestions based on their hobbies
# - Be friendly and conversational
prompt = ChatPromptTemplate.from_messages([
   ('system', "you are a nice conversationst and also remember user's name."),
   MessagesPlaceholder(variable_name='history'),
   ('human', "{input}")
])

# TODO: Create chain (prompt | llm)
chain = prompt | chat_llm

# TODO: Wrap with RunnableWithMessageHistory
conversation = RunnableWithMessageHistory(
   chain,
   get_session_history,
   input_messages_key="input",
   history_messages_key="history"
)

# TODO: Test the conversation
print("="*50)
print("Personal AI Assistant Challenge")
print("="*50)


# Test 1: Introduce yourself
# TODO: conversation.invoke(...)
session_config = {"configurable" : {"session_id" : "my_session1"}};
session_config2 = {"configurable" : {"session_id" : "my_session2"}};


print("\n✓-------- FOR USER 1 -------!")

res = conversation.invoke({
   'input'  : "My name is Anik and I love photography"
}, config=session_config)
print(f"Answer: {res.content}")

# Test 2: Ask for a suggestion
# TODO: conversation.invoke(...)
res = conversation.invoke({
   'input'  : "what activity i should do this weekend"
}, config=session_config)
print(f"Answer: {res.content}")

# Test 3: Check if AI remembers your name
# TODO: conversation.invoke(...)
res = conversation.invoke({
   'input'  : "What's my name again?"
}, config=session_config)
print(f"Answer: {res.content}")


# For session 2
print("\n✓-------- FOR USER 2 -------!")

res = conversation.invoke({
   'input'  : "My name is Manik and I love swimming"
}, config=session_config2)
print(f"Answer: {res.content}")

# Test 2: Ask for a suggestion
# TODO: conversation.invoke(...)
res = conversation.invoke({
   'input'  : "what activity i should do this weekend"
}, config=session_config2)
print(f"Answer: {res.content}")

# Test 3: Check if AI remembers your name
# TODO: conversation.invoke(...)
res = conversation.invoke({
   'input'  : "What's my name again?"
}, config=session_config2)
print(f"Answer: {res.content}")


print("\n✓ Challenge complete!")


