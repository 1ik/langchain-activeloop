# LangChain Learning Course

A hands-on approach to learning LangChain from fundamentals to advanced concepts.

## Structure

Each chapter is organized as follows:

```
chapters/
  001-chapter-name/
    001-chapter-name.html      # Original course content
    001-chapter-name.py        # All code examples in one file
    PROGRESS.md                # Track completion status
    DEPRECATION_REFERENCE.md   # Old vs modern code mappings
```

## Approach

- One chapter = one Python file
- Code is typed manually, not copy-pasted
- Steps are added incrementally within the same file
- Each step is separated by comment headers
- Modern LangChain patterns are used throughout

## Chapter 001: LangChain Zero to Hero

**Topics covered:**
1. Setup and API configuration
2. Basic LLMs and temperature control
3. Chains with PromptTemplate
4. Conversation memory management
5. Vector databases (Chroma)
6. Agents with ReAct framework
7. Custom tools for agents

## Code Modernization

The original course uses deprecated LangChain patterns. This implementation uses current best practices:

- `langchain_openai` instead of `langchain.llms`
- `.invoke()` instead of `.run()` or `.__call__()`
- Pipe operator `|` for chain composition
- `RunnableWithMessageHistory` instead of `ConversationChain`
- Chroma instead of DeepLake for vector storage

See `DEPRECATION_REFERENCE.md` in each chapter for detailed mappings.

## Setup

```bash
pip install langchain langchain-openai langchain-community langchain-core chromadb tiktoken python-dotenv
```

Create a `.env` file:
```
OPENAI_API_KEY=your-key-here
```

## Usage

Run any chapter file:
```bash
python3 chapters/001-langchain-zero-to-hero/001-langchain-zero-to-hero.py
```

## Learning Method

1. Read the HTML guide to understand concepts
2. Type code examples manually into the Python file
3. Run and test each step before moving forward
4. Update PROGRESS.md after completing each step

## Files

- `CLAUDE.md` - Instructions for future AI sessions
- `PROGRESS.md` - Track which steps are completed
- `DEPRECATION_REFERENCE.md` - Old vs new code patterns
- `.env` - API keys (never commit this)

## Progress Tracking

To resume in a new session, check your PROGRESS.md file to see where you left off.

## Course Source

Original course: [ActiveLoop - LangChain 101: From Zero to Hero](https://courses.activeloop.ai/upgraded-langchain-vector-databases-in-production-1/langchain-101-from-zero-to-hero)
