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



# ============================================
# STEP 5: Vector Database with Chroma
# ============================================

from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter, CharacterTextSplitter

# Step 5.1: Create sample documents about different topics
documents = [
    "Dolphins are highly intelligent marine mammals. They live in groups called pods and communicate using clicks and whistles.",
    "Python is a popular programming language known for its simplicity and readability. It's widely used in data science and AI.",
    "The Eiffel Tower is located in Paris, France. It was built in 1889 and stands 330 meters tall.",
    "Climate change is causing global temperatures to rise. This leads to melting ice caps and rising sea levels.",
    "Machine learning is a subset of artificial intelligence. It allows computers to learn from data without being explicitly programmed.",
    "The Amazon rainforest produces 20% of the world's oxygen. It's home to millions of species of plants and animals.",
    "Quantum computing uses quantum mechanics to process information. It has the potential to solve complex problems faster than classical computers.",
    "Photosynthesis is the process by which plants convert sunlight into energy. It produces oxygen as a byproduct."
]

print("\n" + "="*50)
print("STEP 5: Vector Database with Chroma")
print("="*50)
print(f"\n✓ Created {len(documents)} sample documents")
print("Sample document:", documents[0][:50] + "...")


# ============================================
# STEP 5.2: CHUNKING EXPERIMENT - Method 1
# RecursiveCharacterTextSplitter
# ============================================

print("\n" + "="*50)
print("CHUNKING EXPERIMENT: Comparing Methods")
print("="*50)

file_path = "chapters/001-langchain-zero-to-hero/sample_mixed_document.txt"

# Read the mixed-topic document
with open(file_path, "r") as f:
    text = f.read()

print(f"\n📄 Document loaded: {len(text)} characters, {len(text.split())} words")
print(f"First 150 chars: {text[:150]}...")

# Settings
CHUNK_SIZE = 200
CHUNK_OVERLAP = 50

print(f"\n⚙️ Settings: chunk_size={CHUNK_SIZE}, overlap={CHUNK_OVERLAP}")

# METHOD 1: RecursiveCharacterTextSplitter
print("\n" + "-"*50)
print("METHOD 1: RecursiveCharacterTextSplitter")
print("-"*50)
print("Strategy: Splits by paragraph → line → word → char")

recursive_splitter = RecursiveCharacterTextSplitter(
    chunk_size=CHUNK_SIZE,
    chunk_overlap=CHUNK_OVERLAP,
    length_function=len
)

recursive_docs = recursive_splitter.create_documents([text])

print(f"\n✓ Created {len(recursive_docs)} chunks")
print("\nFirst 3 chunks:")

for i, doc in enumerate(recursive_docs[:3]):
    print(f"\n-- chunk {i+1} ({len(doc.page_content)} chars) ---")
    print(doc.page_content)


# METHOD 2: CharacterTextSplitter
print("\n" + "-"*50)
print("METHOD 2: CharacterTextSplitter (separator='\\n\\n')")
print("-"*50)

print("Strategy: Splits ONLY by double newlines (paragraphs)")
print("Note: May create chunks larger than chunk_size if paragraphs are long")

char_splitter = CharacterTextSplitter(
    separator="\n\n",  # Only split by paragraph breaks
    chunk_size=CHUNK_SIZE,
    chunk_overlap=CHUNK_OVERLAP,
    length_function=len,
)

char_docs = char_splitter.create_documents([text])
print(f"\n✓ Created {len(char_docs)} chunks")
print("\nFirst 3 chunks:")

for i, doc in enumerate(char_docs):
    print(f"\n--- Chunk {i+1} ({len(doc.page_content)} chars) ---")
    if len(doc.page_content) > 200:
      print(doc.page_content[:200] + "...")
    else:
      print(doc.page_content)


# METHOD 3: TokenTextSplitter
print("\n" + "-"*50)
print("METHOD 3: TokenTextSplitter")
print("-"*50)
print("Strategy: Splits by TOKENS (not characters)")
print("Note: chunk_size=200 means 200 TOKENS, not 200 characters")
print("Tokens ≈ words (1 token ≈ 4 characters for English)")

from langchain_text_splitters import TokenTextSplitter

token_splitter = TokenTextSplitter(
    chunk_size=CHUNK_SIZE,  # 200 TOKENS (not chars!)
    chunk_overlap=CHUNK_OVERLAP,
)

token_docs = token_splitter.create_documents([text])
print(f"\n✓ Created {len(token_docs)} chunks")
print("\nFirst 3 chunks:")

for i, doc in enumerate(token_docs[:3]):
    print(f"\n--- chunk {i+1} ({len(doc.page_content)} chars, ~{len(doc.page_content)//4} tokens)")
    # Show first 200 chars if chunk is long
    if len(doc.page_content) > 200:
        print(doc.page_content[:200] + "...")
    else:
        print(doc.page_content)

print("\n" + "-"*50)
print("METHOD 4: MarkdownHeaderTextSplitter")
print("-"*50)
print("Strategy: Splits by markdown headers (# and ##)")
print("Note: Our document doesn't use # markdown syntax, so this won't split well")

from langchain_text_splitters import MarkdownHeaderTextSplitter

headers_to_split_on = [
    ("#", "Header 1"),
    ("##", "Header 2")
]

markdown_splitter = MarkdownHeaderTextSplitter(
    headers_to_split_on=headers_to_split_on
)

markdown_docs = markdown_splitter.split_text(text);

if len(markdown_docs) == 1:
    print("⚠️ Only 1 chunk - our document doesn't have # markdown headers!")
    print("This splitter works best with files that have # and ## syntax")
else:
    print("\nFirst 3 chunks:")
    for i, doc in enumerate(markdown_docs[:3]):
        print(f"\n--- Chunk {i+1} ---")
        print(f"Metadata: {doc.metadata}")
        print(f"Content ({len(doc.page_content)} chars):")
        if len(doc.page_content) > 200:
            print(doc.page_content[:200] + "...")
        else:
            print(doc.page_content)

# METHOD 5: SemanticChunker (ADVANCED - Uses AI)
print("\n" + "-"*50)
print("METHOD 5: SemanticChunker (Agentic/AI-Based)")
print("-"*50)
print("Strategy: Uses embeddings to detect topic changes and split intelligently")
print("Note: This requires API calls to OpenAI (costs money, but very smart!)")

from langchain_experimental.text_splitter import SemanticChunker
from langchain_openai import OpenAIEmbeddings

semantic_splitter = SemanticChunker(
    OpenAIEmbeddings(),
    breakpoint_threshold_type="percentile" #split when topic similarity drops
)

print("\n⏳ Analyzing document semantics (calling OpenAI API)...")
semantic_docs = semantic_splitter.create_documents([text])

print(f"\n✓ Created {len(semantic_docs)} chunks (based on topic changes)")
print("\nFirst 3 chunks:")

for i, doc in enumerate(semantic_docs[:3]):
    print(f"\n--- Chunk {i+1} ({len(doc.page_content)} chars) ---")
    # Show first 300 chars for semantic chunks (they're usually bigger)
    if len(doc.page_content) > 300:
        print(doc.page_content[:300] + "...")
    else:
        print(doc.page_content)
