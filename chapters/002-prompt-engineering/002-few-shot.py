from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from dotenv import load_dotenv
load_dotenv()

model = init_chat_model("openai:gpt-4o-mini")

# ============ 2. FEW-SHOT LEARNING ============
print("\n2. FEW-SHOT LEARNING")
print("-" * 50)

# Few-shot: Provide examples to teach the model the pattern
few_shot_prompt = ChatPromptTemplate([
    ("system", "You are a sentiment classifier. Classify the sentiment as positive, negative, or neutral."),
    ("user", "I love this product!"),
    ("assistant", "positive"),
    ("user", "This is terrible."),
    ("assistant", "negative"),
    ("user", "It's okay, nothing special."),
    ("assistant", "neutral"),
    ("user", "{text}")
])

chain = few_shot_prompt | model

test_text = "This exceeded all my expectations!"
response = chain.invoke({"text": test_text})
print(f"Text: {test_text}")
print(f"Sentiment: {response.content}\n")


 # ============ 3. CHAIN PROMPTING ============
print("\n3. CHAIN PROMPTING")
print("-" * 50)

# Chain prompting: Break down complex tasks into steps
# Step 1: Extract key information
extraction_prompt = ChatPromptTemplate([
    ("system", "Extract the main topic from the following text. Reply with just the topic, nothing else."),
    ("user", "{text}")
])

# Step 2: Generate content based on extracted topic
generation_prompt = ChatPromptTemplate([("system", "You are a creative writer. Write a short, engaging sentence about the topic."),
  ("user", "Topic: {topic}")
])

extraction_chain = extraction_prompt | model
generation_chain = generation_prompt | model


input_text = "Machine learning is revolutionizing healthcare by enabling early disease detection."

# Step 1: Extract topic
topic_response = extraction_chain.invoke({"text": input_text})
topic = topic_response.content

# Step 2: Generate based on topic
final_response = generation_chain.invoke({"topic": topic})


print(f"Original text: {input_text}")
print(f"Extracted topic: {topic}")
print(f"Generated sentence: {final_response.content}\n")

 # ============ 4. CHAIN OF THOUGHT (CoT) ============
print("\n4. CHAIN OF THOUGHT (CoT)")
print("-" * 50)

# CoT: Ask the model to think step-by-step
cot_prompt = ChatPromptTemplate([
    ("system", "You are a helpful math tutor. When solving problems, think step-by-step and show your reasoning."),
    ("user", "Solve this problem step-by-step:\n\n{problem}\n\nLet's think step by step:")
])
chain = cot_prompt | model

# Test with a math problem
problem = "If a store has 15 apples and sells 40% of them, then receives a new shipment of 8   apples, how many apples does the store have now?"

response = chain.invoke({"problem": problem})

print(f"Problem: {problem}")
print(f"\nSolution:\n{response.content}\n")

print("="*50)
print("STEP 1 COMPLETED!")
print("="*50)

  # ============ STEP 2STEP 2: Using Prompt Templates ============
  # Topics: PromptTemplate, ChatPromptTemplate, Template Variables

from langchain_core.prompts import PromptTemplate

print("\n\n")
print("="*50)
print("STEP 2: Prompt Templates")
print("="*50)

# ============ 1. BASIC PROMPT TEMPLATE ============
print("\n1. BASIC PROMPT TEMPLATE")
print("-" * 50)

template = PromptTemplate.from_template(
  "write a {tone} product description for a {product} that highlights its {feature}"
)

# Generate different prompts from the same template
prompt1 = template.format(product="smartphone", feature="camera quality", tone="professional")
prompt2 = template.format(product="laptop", feature="batterly life", tone="enthusastic")

print(f"Template: {template.template}\n")
print(f"Prompt 1: {prompt1}")
print(f"Prompt 2: {prompt2}\n")

# ============ STEP 3: Few-Shot Prompts and Example Selectors ============
  # Real-world use case: Customer Support Ticket Classification

print("\n\n")
print("="*50)
print("STEP 3: Few-Shot Learning - Customer Support Bot")
print("="*50)

# ============ SCENARIO ============
# You're building a customer support system that needs to:
# 1. Categorize tickets into departments
# 2. Extract urgency level
# 3. Use consistent format
#
# Problem: Just telling the LLM "categorize this" gives inconsistent results
# Solution: Show it examples of how you want it done!

# ============ 1. WITHOUT FEW-SHOT (See the problem) ============
print("-" * 50)

basic_prompt = ChatPromptTemplate([
  ("system", "You are a customer support classifier. Categorize tickets into: BILLING, TECHNICAL, ACCOUNT, or GENERAL. Also indicate urgency: LOW, MEDIUM, HIGH."),
  ("user", "{ticket}")
])
chain = basic_prompt | model

ticket1 = "I can't log into my account and I have an important meeting in 10 minutes!"
response1 = chain.invoke({"ticket": ticket1})

print(f"Ticket: {ticket1}")
print(f"Response: {response1.content}")
print("❌ Notice: The format might be verbose or inconsistent\n")



# ============ 2. WITH FEW-SHOT (See the improvement!) ============
print("\n2. WITH FEW-SHOT EXAMPLES (Consistent!)")
print("-" * 50)

# Show the LLM EXACTLY how you want it to respond
  # Show the LLM EXACTLY how you want it to respond
few_shot_prompt = ChatPromptTemplate([
  ("system", "You are a customer support classifier. Follow these examples exactly:"),

  # Example 1: Technical issue, high urgency
  ("user", "My app keeps crashing when I try to upload files!"),
  ("assistant", "TECHNICAL | HIGH"),

  # Example 2: Billing question, low urgency
  ("user", "What payment methods do you accept?"),
  ("assistant", "BILLING | LOW"),

  # Example 3: Account issue, medium urgency
  ("user", "I need to update my email address on my account"),
  ("assistant", "ACCOUNT | MEDIUM"),

  # Example 4: General inquiry, low urgency
  ("user", "Do you have a mobile app?"),
  ("assistant", "GENERAL | LOW"),

  # Now the actual ticket to classify
  ("user", "{ticket}")
])

chain = few_shot_prompt | model
 # Test with new tickets
test_tickets = [
    "I was charged twice for my subscription!",
    "How do I reset my password?",
    "When will the new feature be available?",
    ticket1  # Same ticket as before
]

print("Testing with few-shot examples:\n")
for ticket in test_tickets:
    response = chain.invoke({"ticket": ticket})
    print(f"Ticket: {ticket}")
    print(f"Classification: {response.content}")
    print()

print("✅ Notice: Consistent format every time: 'CATEGORY | URGENCY'\n")


# ============ 3. DYNAMIC FEW-SHOT (Smart Example Selection) ============
print("\n3. DYNAMIC FEW-SHOT (Adapts to Input Length)")
print("-" * 50)

from langchain_core.example_selectors import LengthBasedExampleSelector
from langchain_core.prompts import FewShotPromptTemplate

# Problem: If you have 20 examples but customer writes a LONG ticket,
# you'll run out of tokens! 
#
# Solution: Use LengthBasedExampleSelector to include:
# - MORE examples for short tickets (plenty of room)
# - FEWER examples for long tickets (save tokens)
  # ============ 4. SEMANTIC SIMILARITY SELECTOR (The Smart One!) ============

from langchain_core.example_selectors import SemanticSimilarityExampleSelector
from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings

# More diverse set of support examples
support_examples = [
  {"ticket": "I can't log into my account", "classification": "ACCOUNT | HIGH"},
  {"ticket": "Forgot my password", "classification": "ACCOUNT | HIGH"},
  {"ticket": "I was charged twice this month", "classification": "BILLING | HIGH"},
  {"ticket": "Refund request for cancelled order", "classification": "BILLING | MEDIUM"},
  {"ticket": "App crashes when I upload files", "classification": "TECHNICAL | HIGH"},
  {"ticket": "Website is loading very slowly", "classification": "TECHNICAL | MEDIUM"},
  {"ticket": "Do you have a mobile app?", "classification": "GENERAL | LOW"},
  {"ticket": "What are your business hours?", "classification": "GENERAL | LOW"},
]

print("Creating semantic selector (this uses embeddings)...\n")

semantic_selector = SemanticSimilarityExampleSelector.from_examples(
  support_examples,  # Our training examples
  OpenAIEmbeddings(),  # Uses OpenAI to create embeddings
  Chroma,  # Vector store to save embeddings
  k=3,  # Pick the top 3 most similar examples
)

# Create the prompt template with semantic selector
semantic_prompt = FewShotPromptTemplate(
    example_selector=semantic_selector,
    example_prompt=PromptTemplate.from_template(
        "Ticket: {ticket}\nClassification: {classification}"
    ),
    prefix="Classify the support ticket based on similar examples:",
    suffix="\nTicket: {ticket}\nClassification:",
    input_variables=["ticket"],
)


# Test Case 1: Login-related question
print("TEST 1: User question about LOGIN")
print("-" * 50)
test1 = "My password isn't working"

 # See which examples the selector picks
selected1 = semantic_selector.select_examples({"ticket": test1})
print(f"Question: '{test1}'")
print(f"\nSelector picked these {len(selected1)} MOST SIMILAR examples:")
for i, ex in enumerate(selected1, 1):
    print(f"  {i}. '{ex['ticket']}' → {ex['classification']}")
print("\n✅ Notice: All examples are about ACCOUNT/LOGIN issues!\n")



# Test Case 2: Billing-related question
print("TEST 2: User question about BILLING")
print("-" * 50)
test2 = "Why was I billed twice?"

selected2 = semantic_selector.select_examples({"ticket": test2})
print(f"Question: '{test2}'")
print(f"\nSelector picked these {len(selected2)} MOST SIMILAR examples:")
for i, ex in enumerate(selected2, 1):
    print(f"  {i}. '{ex['ticket']}' → {ex['classification']}")
print("\n✅ Notice: All examples are about BILLING issues!\n")

# Test Case 3: Technical question
print("TEST 3: User question about TECHNICAL issues")
print("-" * 50)
test3 = "The app keeps freezing on my phone"

selected3 = semantic_selector.select_examples({"ticket": test3})
print(f"Question: '{test3}'")
print(f"\nSelector picked these {len(selected3)} MOST SIMILAR examples:")
for i, ex in enumerate(selected3, 1):
    print(f"  {i}. '{ex['ticket']}' → {ex['classification']}")
print("\n✅ Notice: All examples are about TECHNICAL issues!\n")

print("="*50)
print("KEY INSIGHT:")
print("="*50)
print("Semantic selector picks RELEVANT examples based on MEANING,")
print("not just size! This gives the LLM better context for classification.")
print("="*50)

print("\n" + "="*50)
print("STEP 3 COMPLETED!")
print("="*50)


# ============ STEP 4: Managing Outputs with Output Parsers ============
# Topics: Structured Output with Pydantic, Modern .with_structured_output()


