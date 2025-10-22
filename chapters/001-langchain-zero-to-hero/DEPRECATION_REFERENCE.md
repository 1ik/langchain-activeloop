# LangChain Deprecation Reference - Chapter 001

This document maps OLD (deprecated) code from the HTML guide to MODERN (2025) LangChain code.

---

## ❌ STEP 2: LLMs (DEPRECATED)

```python
# OLD - DEPRECATED
from langchain.llms import OpenAI
llm = OpenAI(model="gpt-3.5-turbo-instruct", temperature=0.9)
response = llm(text)
```

## ✅ STEP 2: LLMs (MODERN)

```python
# NEW - MODERN
from langchain_openai import OpenAI
llm = OpenAI(model="gpt-3.5-turbo-instruct", temperature=0.9)
response = llm.invoke(text)
```

**Changes:**
- Import from `langchain_openai` not `langchain.llms`
- Use `.invoke()` instead of calling directly `llm(text)`

---

## ❌ STEP 3: Chains (DEPRECATED)

```python
# OLD - DEPRECATED
from langchain.prompts import PromptTemplate
from langchain.llms import OpenAI
from langchain.chains import LLMChain

chain = LLMChain(llm=llm, prompt=prompt)
result = chain.run("input")
```

## ✅ STEP 3: Chains (MODERN)

```python
# NEW - MODERN
from langchain_core.prompts import PromptTemplate
from langchain_openai import OpenAI

# Simple approach: pipe operator
chain = prompt | llm
result = chain.invoke({"product": "input"})

# OR with LLMChain (still works but use .invoke)
from langchain.chains import LLMChain
chain = LLMChain(llm=llm, prompt=prompt)
result = chain.invoke({"product": "input"})['text']
```

**Changes:**
- Prefer pipe operator `|` for simple chains
- Use `.invoke()` instead of `.run()`
- `.invoke()` returns a dict, access with `['text']`

---

## ❌ STEP 4: Memory (DEPRECATED)

```python
# OLD - DEPRECATED
from langchain.llms import OpenAI
from langchain.chains import ConversationChain
from langchain.memory import ConversationBufferMemory

llm = OpenAI(model="gpt-3.5-turbo-instruct", temperature=0)
conversation = ConversationChain(
    llm=llm,
    verbose=True,
    memory=ConversationBufferMemory()
)
conversation.predict(input="Tell me about yourself.")
```

## ✅ STEP 4: Memory (MODERN)

```python
# NEW - MODERN
from langchain_openai import ChatOpenAI
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

chat_llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)

# Store for chat histories
store = {}

def get_session_history(session_id: str):
    if session_id not in store:
        store[session_id] = InMemoryChatMessageHistory()
    return store[session_id]

# Prompt with history placeholder
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant."),
    MessagesPlaceholder(variable_name="history"),
    ("human", "{input}")
])

chain = prompt | chat_llm

conversation = RunnableWithMessageHistory(
    chain,
    get_session_history,
    input_messages_key="input",
    history_messages_key="history"
)

# Use with session config
response = conversation.invoke(
    {"input": "Tell me about yourself."},
    config={"configurable": {"session_id": "session_1"}}
)
print(response.content)
```

**Changes:**
- Use `ChatOpenAI` instead of `OpenAI` for conversations
- `ConversationChain` + `ConversationBufferMemory` → `RunnableWithMessageHistory`
- Manual session management with `get_session_history` function
- Use `ChatPromptTemplate` with `MessagesPlaceholder`
- Access response with `.content`

---

## ❌ STEP 5: Vector Database (DEPRECATED)

```python
# OLD - DEPRECATED (with DeepLake)
from langchain.embeddings.openai import OpenAIEmbeddings
from langchain.vectorstores import DeepLake
from langchain.text_splitter import RecursiveCharacterTextSplitter

embeddings = OpenAIEmbeddings(model="text-embedding-ada-002")
db = DeepLake(dataset_path=path, embedding_function=embeddings)
db.add_documents(docs)
```

## ✅ STEP 5: Vector Database (MODERN v1.0 with Chroma)

```python
# NEW - MODERN v1.0 (with Chroma)
from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document

# Create embeddings
embeddings = OpenAIEmbeddings(model="text-embedding-3-small")

# Create documents
texts = [
    "Napoleon Bonaparte was born in 15 August 1769",
    "Louis XIV was born in 5 September 1638"
]
text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=0)
docs = text_splitter.create_documents(texts)

# Create vector store with persistence
vector_store = Chroma(
    collection_name="historical_facts",
    embedding_function=embeddings,
    persist_directory="./chroma_db"
)

# Add documents
vector_store.add_documents(documents=docs)

# Query
results = vector_store.similarity_search("When was Napoleon born?", k=2)
for doc in results:
    print(doc.page_content)

# Use as retriever
retriever = vector_store.as_retriever(search_kwargs={"k": 2})
docs = retriever.invoke("When was Napoleon born?")
```

**Changes:**
- Import from `langchain_chroma` (dedicated package, not community)
- Use `text-embedding-3-small` (newer, better, cheaper than ada-002)
- Import from `langchain_text_splitters` (new module)
- Use `.similarity_search()` or `.as_retriever()` for querying
- Persistent storage with `persist_directory`

---

## ❌ STEP 6: Retrieval QA + Agents (DEPRECATED)

```python
# OLD - DEPRECATED
from langchain.chains import RetrievalQA
from langchain.agents import initialize_agent, Tool, AgentType

retrieval_qa = RetrievalQA.from_chain_type(
    llm=llm,
    chain_type="stuff",
    retriever=db.as_retriever()
)

tools = [
    Tool(
        name="Retrieval QA System",
        func=retrieval_qa.run,
        description="Useful for answering questions."
    )
]

agent = initialize_agent(
    tools,
    llm,
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    verbose=True
)

response = agent.run("question")
```

## ✅ STEP 6: Agents with Retrieval (MODERN v1.0)

```python
# NEW - MODERN v1.0
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI

# Assume vector_store is already created from Step 5
retriever = vector_store.as_retriever(search_kwargs={"k": 2})

# Define retrieval tool as a simple function
def search_knowledge_base(query: str) -> str:
    """Search the knowledge base for historical facts."""
    docs = retriever.invoke(query)
    return "\n".join([doc.page_content for doc in docs])

# Create agent with v1.0 API (super simple!)
agent = create_agent(
    model="gpt-4o-mini",  # or use ChatOpenAI instance
    tools=[search_knowledge_base],
    system_prompt="You are a helpful assistant with access to historical facts. Use the search tool to answer questions accurately."
)

# Use the agent
response = agent.invoke({
    "messages": [{"role": "user", "content": "When was Napoleon born?"}]
})

print(response["messages"][-1].content)
```

**Changes:**
- `initialize_agent()` + `AgentExecutor` → `create_agent()` (v1.0 simplified API)
- `RetrievalQA.from_chain_type()` → Just use `.as_retriever()` directly
- Tools are just Python functions (no `@tool` decorator required)
- Built on LangGraph automatically
- Much simpler API: just pass model, tools, and system_prompt
- Use `.invoke()` with messages format

---

## ❌ STEP 7: Multiple Tools (DEPRECATED)

```python
# OLD - DEPRECATED
from langchain.utilities import GoogleSearchAPIWrapper

search = GoogleSearchAPIWrapper()
tools = [
    Tool(
        name="Search",
        func=search.run,
        description="useful for finding information"
    )
]
```

## ✅ STEP 7: Multiple Tools with Agent (MODERN v1.0)

```python
# NEW - MODERN v1.0
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI

# Define tools as simple Python functions
def get_weather(city: str) -> str:
    """Get the weather for a given city."""
    # In real app, call weather API
    return f"It's sunny in {city}!"

def calculate(expression: str) -> str:
    """Calculate a mathematical expression."""
    try:
        result = eval(expression)
        return f"The result is: {result}"
    except:
        return "Invalid expression"

def search_web(query: str) -> str:
    """Search the web for information."""
    # In real app, use Tavily or DuckDuckGo
    return f"Search results for: {query}"

# Create agent with multiple tools (v1.0 API)
agent = create_agent(
    model="gpt-4o-mini",
    tools=[get_weather, calculate, search_web],
    system_prompt="You are a helpful assistant. Use tools when needed to answer user questions."
)

# Use the agent
response = agent.invoke({
    "messages": [{"role": "user", "content": "What's 25 * 4 and what's the weather in Tokyo?"}]
})

print(response["messages"][-1].content)
```

**Changes:**
- `initialize_agent()` → `create_agent()` (v1.0 simplified API)
- Tools are just Python functions (no `@tool` decorator or `Tool` class needed)
- `create_agent` automatically handles tool calling via LangGraph
- Much cleaner and simpler code
- Works with any model that supports tool calling

---

## Summary of Key Changes (v1.0)

| Concept | OLD (HTML Guide) | NEW (v1.0 - 2025) |
|---------|------------------|-------------------|
| **Imports** | `langchain.llms`, `langchain.embeddings` | `langchain_openai`, `langchain_chroma` |
| **Method Calls** | `.run()`, `.__call__()`, `.predict()` | `.invoke()` |
| **Chains** | `LLMChain` | Pipe operator `\|` |
| **Memory** | `ConversationChain` + `ConversationBufferMemory` | `RunnableWithMessageHistory` |
| **Vector DB** | DeepLake | Chroma (`langchain_chroma`) |
| **Agents** | `initialize_agent()` + `AgentExecutor` | `create_agent()` (v1.0) |
| **Tools** | `Tool(name=..., func=...)` | Python functions (no decorator needed) |
| **Embeddings** | `text-embedding-ada-002` | `text-embedding-3-small` |

---

## Installation Requirements (v1.0)

```bash
# Python 3.10+ required for v1.0
pip install langchain langchain-openai langchain-chroma langchain-core tiktoken python-dotenv

# Optional: For agents with memory
pip install langgraph langgraph-checkpoint-sqlite
```

## Important Notes

- **Python 3.10+** required for LangChain v1.0
- **LangGraph**: All agents built with `create_agent` use LangGraph under the hood
- **Simpler API**: v1.0 focuses on simplicity - tools are just functions, agents are one-liners
- **Migration**: Old code still works but shows deprecation warnings
