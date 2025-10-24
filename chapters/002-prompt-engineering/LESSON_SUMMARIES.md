# Chapter 002: Lesson Summaries

## Lesson 1: Learning How to Prompt

### Core Techniques

**Role Prompting**
- Assign the model a specific identity before requesting output
- Example: "As a copywriter..." or "As a futuristic robot band conductor"
- Helps guide responses by establishing context and perspective

**Few-Shot Prompting**
- Provide examples of desired input-output pairs
- Model learns from examples rather than explicit instructions
- Structure: Include 2-3 examples, then present actual query

**Chain Prompting**
- Chain consecutive prompts where each output becomes the next input
- Breaks complex problems into manageable steps
- Builds contextual understanding progressively

**Chain of Thought (CoT) Prompting**
- Encourages models to explain reasoning process
- Most effective with models having ~100 billion+ parameters
- Better for arithmetic, logic, and symbolic reasoning tasks

### Best Practices
- Be specific with adequate context
- Encourage reasoning by requesting explanations
- Force conciseness by specifying output length
- Iterate and refine prompts based on results

### Common Mistakes
- Vague prompts lacking context
- Contradictory instructions
- Missing guidance on focus areas

---

## Lesson 2: Using Prompt Templates

### PromptTemplate
Structured pattern for constructing consistent prompts with:
- **input_variables**: List of placeholder names
- **template**: Formatted string with placeholders (e.g., `{query}`)
- Chain with LLM using pipe operator (`|`)

### FewShotPromptTemplate
Leverages example-based learning with:
- List of examples with input-output pairs
- example_prompt defining how examples display
- Prefix and suffix text wrapping examples
- input_variables for dynamic content

### LengthBasedExampleSelector
Intelligently selects examples based on query length to:
- Prevent context window overflow
- Maintain instructional value
- Manage token efficiency

### Persistence
- Save templates to JSON or YAML using `.save()`
- Reload via `load_prompt()` function

---

## Lesson 3: Few-Shot Prompts and Example Selectors

### Three Approaches

**1. Alternating Human/AI Messages**
- Uses ChatPromptTemplate with message templates
- Ideal for chat-oriented applications
- Example: translating English to pirate language

**2. Few-Shot Prompt Templates**
- FewShotPromptTemplate for customizable formatting
- Requires manual example creation
- Uses prefix/suffix structure with separators

**3. Example Selectors**

**Length-Based Selector:**
- LengthBasedExampleSelector adapts example quantity
- Fewer examples for longer queries
- Manages context window constraints

**Semantic Similarity Selector:**
- SemanticSimilarityExampleSelector retrieves semantically similar examples
- Uses embeddings and vector databases (Deep Lake/Chroma)
- Dynamic, relevant example selection

---

## Lesson 4: Managing Outputs with Output Parsers

### Three Parser Types

**1. PydanticOutputParser**
Most powerful option using Pydantic's BaseModel:
- Defines expected outputs with types and descriptions
- Includes validators for format checking
- Converts JSON responses to Python objects
- Requires capable models (like GPT-4)

**2. CommaSeparatedListOutputParser**
- Simple parser for comma-separated outputs
- No configuration required
- Generates lists without metadata

**3. StructuredOutputParser**
- Original LangChain implementation
- Supports multiple text outputs
- Lacks type flexibility vs Pydantic

### Error Handling

**OutputFixingParser**
- Uses LLM to correct formatting errors
- Examines response and parser schema
- Best for key mismatches

**RetryWithErrorOutputParser**
- Provides context from output and original prompt
- Better for missing fields
- Uses `parse_with_prompt()` for superior results

### Best Practices
- Wrap parsing in try-except blocks
- Use recovery classes to reduce API calls
- Choose appropriate parser for use case

---

## Lesson 5: Improving News Articles Summarizer

### Implementation Workflow

1. **Install Dependencies**: langchain-openai, langchain-community, newspaper3k
2. **Web Scraping**: requests library with User-Agent headers
3. **Content Extraction**: newspaper library for titles and text
4. **Prompt Engineering**: Templates with format instructions and examples
5. **Model Invocation**: ChatOpenAI (GPT-3.5 or GPT-4)
6. **Output Validation**: Pydantic validators for quality

### Key Techniques

**Few-Shot Learning**
- Provide example outputs to guide formatting
- "As an advanced AI, you've been tasked to summarize online articles into bulleted points..."
- Conditions model for structured, consistent results

**PydanticOutputParser**
- Enforces structured output
- ArticleSummary class with title and summary fields
- Validators ensure minimum quality (e.g., 3+ bullet points)

### Advantages
- Structured, machine-readable outputs
- Validators guarantee quality
- Few-shot examples improve consistency

---

## Lesson 6: Creating Knowledge Graphs from Textual Data

### Core Concepts

**Knowledge Graphs vs Knowledge Bases**
- Knowledge base: Structured information about a domain
- Knowledge graph: KB structured as a graph
- Nodes = entities, Edges = relations

### Two-Step Process

**1. Named Entity Recognition (NER)**
- Extract entities that become graph nodes

**2. Relation Classification (RC)**
- Extract relationships forming graph edges

Combined: **Relation Extraction (RE)**

### Implementation with LangChain

**KNOWLEDGE_TRIPLE_EXTRACTION_PROMPT**
- Few-shot examples showing extraction format
- Instructions for identifying subjects, predicates, objects
- Delimiter-separated output (using `<|>`)

**Example:**
- Input: "Paris is the capital of France. The Eiffel Tower is in Paris."
- Output: `(Paris, is the capital of, France)<|>(Eiffel Tower, is in, Paris)`

### Visualization

**NetworkX**: Creates directed graphs from triplet data
**PyVis**: Generates interactive HTML visualizations

### Key Pattern
```python
def parse_triples(response, delimiter):
    return response.split(delimiter)

def create_graph_from_triplets(triplets):
    G = nx.DiGraph()
    for triplet in triplets:
        subject, predicate, obj = triplet.strip().split(',')
        G.add_edge(subject.strip(), obj.strip(), label=predicate.strip())
    return G
```

### Enhancement Techniques
- **Entity Linking**: Normalize equivalent entities
- **Source Tracking**: Record origin of each relation

---

## Summary of Modern LangChain Patterns

### Prompt Templates (LATEST)
```python
from langchain_core.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are helpful"),
    ("user", "{input}")
])
chain = prompt | llm
```

### Structured Output (LATEST - Provider-Native)
```python
from pydantic import BaseModel
llm = init_chat_model("gpt-4o")
structured_llm = llm.with_structured_output(ResponseSchema)
result = structured_llm.invoke("text")
```

### Few-Shot with Semantic Selector (Still Relevant)
```python
from langchain_core.example_selectors import SemanticSimilarityExampleSelector
from langchain_chroma import Chroma

example_selector = SemanticSimilarityExampleSelector.from_examples(
    examples,
    OpenAIEmbeddings(),
    Chroma,
    k=2
)
```
