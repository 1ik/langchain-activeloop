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

## ✅ STEP 5: Vector Database (MODERN with Chroma)

```python
# NEW - MODERN (with Chroma)
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_text_splitters import RecursiveCharacterTextSplitter

embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
db = Chroma.from_documents(
    documents=docs,
    embedding=embeddings,
    persist_directory="./chroma_db"
)
```

**Changes:**
- Import from `langchain_openai` not `langchain.embeddings.openai`
- Use Chroma instead of DeepLake (user preference + more popular)
- Import from `langchain_community.vectorstores`
- Use `text-embedding-3-small` (newer, better model)
- Import from `langchain_text_splitters` (new module)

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

## ✅ STEP 6: Retrieval QA + Agents (MODERN)

```python
# NEW - MODERN
from langchain.chains import create_retrieval_chain
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate
from langchain.agents import create_react_agent, AgentExecutor
from langchain_core.tools import tool

# Modern Retrieval Chain
system_prompt = "Use the following context to answer questions: {context}"
prompt = ChatPromptTemplate.from_messages([
    ("system", system_prompt),
    ("human", "{input}")
])

question_answer_chain = create_stuff_documents_chain(llm, prompt)
rag_chain = create_retrieval_chain(db.as_retriever(), question_answer_chain)

# Modern Agent with Tools
@tool
def retrieval_qa_tool(query: str) -> str:
    """Useful for answering questions using the knowledge base."""
    result = rag_chain.invoke({"input": query})
    return result["answer"]

tools = [retrieval_qa_tool]

# Create agent
from langchain import hub
react_prompt = hub.pull("hwchase17/react")
agent = create_react_agent(llm, tools, react_prompt)
agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)

# Use agent
response = agent_executor.invoke({"input": "question"})
print(response["output"])
```

**Changes:**
- `RetrievalQA.from_chain_type()` → `create_retrieval_chain()`
- `initialize_agent()` → `create_react_agent()` + `AgentExecutor`
- `Tool` class → `@tool` decorator
- Use `ChatPromptTemplate` for retrieval
- `.run()` → `.invoke()`
- Pull prompt from hub: `hub.pull("hwchase17/react")`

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

## ✅ STEP 7: Multiple Tools (MODERN)

```python
# NEW - MODERN
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_core.tools import tool

# Use DuckDuckGo (no API key needed) or Tavily (better)
search = DuckDuckGoSearchRun()

@tool
def web_search(query: str) -> str:
    """Search the web for current information."""
    return search.run(query)

@tool
def summarize_text(text: str) -> str:
    """Summarize the given text."""
    prompt = f"Summarize this: {text}"
    return llm.invoke(prompt)

tools = [web_search, summarize_text]
```

**Changes:**
- Use `@tool` decorator instead of `Tool` class
- GoogleSearchAPIWrapper → DuckDuckGoSearchRun (no API key) or TavilySearch
- Import from `langchain_community.tools`

---

## Summary of Key Changes

| Concept | OLD | NEW |
|---------|-----|-----|
| **Imports** | `langchain.llms`, `langchain.embeddings` | `langchain_openai`, `langchain_community` |
| **Method Calls** | `.run()`, `.__call__()`, `.predict()` | `.invoke()` |
| **Chains** | `LLMChain` | Pipe operator `\|` or `.invoke()` |
| **Memory** | `ConversationChain` + `ConversationBufferMemory` | `RunnableWithMessageHistory` |
| **Vector DB** | DeepLake | Chroma |
| **Agents** | `initialize_agent()` | `create_react_agent()` + `AgentExecutor` |
| **Tools** | `Tool(name=..., func=...)` | `@tool` decorator |
| **Embeddings** | `text-embedding-ada-002` | `text-embedding-3-small` |

---

## Installation Requirements (Updated)

```bash
pip install langchain langchain-openai langchain-community langchain-core chromadb tiktoken python-dotenv
```
