# Chapter 001: LangChain Zero to Hero - Progress Tracker

## Progress Status

- [x] Step 1: Installation and Setup
- [x] Step 2: Basic LLMs
- [x] Step 3: Chains (PromptTemplate + LLMChain)
- [x] Step 4: Memory (Conversation History)
- [x] Challenge: Personal AI Assistant (multi-session support)
- [x] Step 5: Vector Database with Chroma
  - [x] Step 5.1: Sample documents created
  - [x] Step 5.2: Chunking methods experiment (5 methods tested)
  - [x] Step 5.3: Create embeddings and initialize Chroma
  - [x] Step 5.4: Add documents to vector database
  - [x] Step 5.5: Perform similarity search
  - [x] Step 5.6: Build Q&A system with retriever
- [x] Step 6: Agents (ReAct pattern with tools)
- [x] Step 7: Tools (advanced custom tools with agents)

## Current Step
✅ Chapter 001 Complete!

## Notes
- Using Chroma instead of Deep Lake for vector database
- All steps are in one file: 001-langchain-zero-to-hero.py
- Completed chunking experiment comparing 5 methods:
  1. RecursiveCharacterTextSplitter (best general purpose)
  2. CharacterTextSplitter (splits by separator)
  3. TokenTextSplitter (token-based splitting)
  4. MarkdownHeaderTextSplitter (for markdown files)
  5. SemanticChunker (AI-based topic detection)
- Chose to use SemanticChunker for vector database (AI-powered chunking)
- Used sample_mixed_document.txt as data source instead of hardcoded facts
- Experimented with vector search - discovered embeddings can match on word similarities (e.g., "Buntificial" matching "artificial" due to shared "ficial" substring)
- Built RAG (Retrieval-Augmented Generation) Q&A system:
  - Used `.as_retriever()` to convert vector store to retriever interface
  - Implemented LCEL syntax (prompt | llm) for modern chain creation
  - Learned RAG is stateless (no memory between questions)
  - Discovered prompt engineering importance: strict prompts make LLM follow context exactly
  - Created separate file: 001-build-qa.py for Q&A system
  - Key insight: Retriever finds similar docs, but LLM can still filter/refuse nonsensical content
- Built Agents with ReAct pattern:
  - Plain functions with type hints + docstring = automatic tools (NO @tool decorator in current stable)
  - Used `create_react_agent` from `langgraph.prebuilt` (current stable, waiting for LangChain v1.0)
  - Created 2 tools: temperature checker and calculator
  - Agent follows ReAct (Reasoning + Acting) pattern
  - Agent autonomously decides which tool to use based on question
  - Created separate file: agent.py for agent experiments
  - Note: LangChain v1.0 will use `create_agent` from `langchain.agents` (not released yet)
- Built Advanced Custom Tools:
  - Created tools with multiple parameters (e.g., `num_results` in search)
  - Implemented default parameter values
  - Added error handling in tools (stock symbol validation, currency conversion)
  - Created realistic tool examples: web search, currency converter, stock price checker
  - Learned that agents have freedom to choose whether to use tools
  - Discovered that explicit tool mentions in questions increase tool usage
  - Created separate file: advanced-tools.py
  - Key insight: Agent decides autonomously - can answer from knowledge OR use tools

## How to Use This File
1. After completing each step, mark it with [x] instead of [ ]
2. Update "Current Step" to the next step
3. Add any notes about what you learned or issues you faced

## Next Session Instructions
If starting a new Claude Code session, tell Claude:
"Read my PROGRESS.md file in chapters/001-langchain-zero-to-hero/ and continue from where I left off"
