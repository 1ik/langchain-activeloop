# Chapter 002: Prompt Engineering & Advanced Techniques - Progress Tracker

## Progress Status

- [x] Step 1: Learning How to Prompt (Role, Few-Shot, Chain, CoT)
- [x] Step 2: Using Prompt Templates (PromptTemplate, ChatPromptTemplate)
- [x] Step 3: Few-Shot Prompts and Example Selectors (with Semantic Similarity!)
- [ ] Step 4: Managing Outputs with Output Parsers
- [ ] Step 5: Building a News Articles Summarizer (Practical Project)
- [ ] Step 6: Creating Knowledge Graphs from Text Data

## Current Step
Step 4: Managing Outputs with Output Parsers (Next session)

## Session Notes - 2025-10-24
- ✅ Completed Steps 1-3 successfully
- ✅ Learned prompt engineering techniques: role, few-shot, chain, CoT
- ✅ Mastered prompt templates and variable substitution
- ✅ Implemented semantic similarity example selector (SemanticSimilarityExampleSelector)
- 📚 Key insight: Semantic selectors pick RELEVANT examples based on meaning, not just size
- 📝 File created: `002-few-shot.py` with all completed steps
- 🎯 Next: Output parsers with `.with_structured_output()` for structured data

## Chapter Overview
This chapter focuses on prompt engineering techniques and building practical LLM applications with structured outputs. Topics include:

1. **Prompt Engineering Basics** - Role prompting, few-shot learning, chain prompting, Chain of Thought
2. **Prompt Templates** - PromptTemplate, ChatPromptTemplate for consistent, reusable prompts
3. **Few-Shot Learning** - Example selectors (length-based, semantic similarity) for dynamic examples
4. **Output Parsers** - PydanticOutputParser for structured outputs with validation
5. **Practical Project** - News summarizer using few-shot learning + output parsing
6. **Knowledge Graphs** - Extract entities and relationships from text using NER/RE

## Modern LangChain Patterns (2025)

### ✅ Prompt Templates - VERIFIED LATEST
```python
from langchain_core.prompts import ChatPromptTemplate

# Modern syntax (latest)
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant"),
    ("user", "Tell me about {topic}")
])

# Use with LCEL pipe syntax
chain = prompt | llm
```

### ✅ Output Parsers - VERIFIED LATEST
```python
from pydantic import BaseModel, Field
from langchain.chat_models import init_chat_model

# Modern structured output (latest - uses model's native capabilities)
class ResponseSchema(BaseModel):
    summary: str = Field(description="Brief summary")
    sentiment: str = Field(description="Sentiment: positive/negative/neutral")

llm = init_chat_model("gpt-4o")
structured_llm = llm.with_structured_output(ResponseSchema)
result = structured_llm.invoke("Analyze this text...")
```

**IMPORTANT:**
- Modern LangChain uses `.with_structured_output()` (provider-native structured output)
- Old approach: PydanticOutputParser (still works but less efficient)
- New approach: Structured output built into model invocation

### ✅ Few-Shot Learning - VERIFIED LATEST
```python
# Dynamic few-shot with LangSmith (modern approach)
# Uses keyword-based similarity (BM25-like algorithm)

# Alternative: Manual example selection with SemanticSimilarityExampleSelector
from langchain_core.example_selectors import SemanticSimilarityExampleSelector
from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings

examples = [
    {"input": "happy", "output": "sad"},
    {"input": "tall", "output": "short"},
]

example_selector = SemanticSimilarityExampleSelector.from_examples(
    examples,
    OpenAIEmbeddings(),
    Chroma,
    k=2
)
```

## Key Differences from HTML Course Content

### Output Parsers
- **HTML shows**: PydanticOutputParser as primary method
- **Modern LangChain**: Uses `.with_structured_output()` on models
- **Why**: Provider-native structured output is more reliable and efficient
- **We'll learn**: Both approaches (old for understanding, new for production)

### Example Selectors
- **HTML shows**: Manual FewShotPromptTemplate setup
- **Modern LangChain**: LangSmith Dataset with dynamic few-shot selection
- **We'll learn**: Semantic similarity selectors (still relevant and powerful)

## Notes
- File pattern: `002-prompt-engineering.py` (all steps in ONE file)
- Use modern imports: `from langchain_core.prompts import ChatPromptTemplate`
- Use LCEL syntax: `prompt | llm` for chaining
- Focus on provider-native structured output over manual parsing when possible

## How to Use This File
1. After completing each step, mark it with [x] instead of [ ]
2. Update "Current Step" to the next step
3. Add any notes about what you learned or issues you faced

## Next Session Instructions
If starting a new Claude Code session, tell Claude:
"Read my PROGRESS.md file in chapters/002-prompt-engineering/ and continue from where I left off"
