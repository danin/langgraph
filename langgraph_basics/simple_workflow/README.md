# Simple Workflow - LangGraph Examples

This project demonstrates various LangGraph workflow patterns including prompt chaining, parallel execution, and conditional routing. It serves as a learning resource for building AI workflows using LangGraph.

## References

1. https://docs.langchain.com/oss/python/langgraph/workflows-agents
2. https://www.youtube.com/watch?v=aHCDrAbH_go

## Overview

This project contains examples of different workflow patterns using LangGraph:

- **Structured Output & Tools**: Basic LLM usage with structured output and tool binding
- **Prompt Chaining**: Sequential workflows where each step processes the previous output
- **Parallel Execution**: Running multiple LLM calls in parallel and aggregating results
- **Conditional Routing**: Using LLM decisions to route to different workflow nodes

## Project Structure

### `main.py`
Demonstrates basic LangChain/LangGraph concepts:
- Structured output using Pydantic models
- Tool binding to LLM (multiply and addition functions)
- Basic LLM invocation with ChatOpenAI

**Key Features:**
- Creates a `SearchQuery` schema for structured output
- Binds custom tools (multiply, addition) to the LLM
- Shows how to invoke LLM with structured output and tools

### `prompt_chaining.py`
Implements a sequential workflow for joke generation and improvement:
- Generates an initial joke based on a topic
- Conditionally improves the joke if it doesn't meet criteria
- Polishes the joke to ensure it's under 100 characters

**Workflow Steps:**
1. Generate joke from topic
2. Check if joke contains "?" or "!" (conditional routing)
3. If fails check, improve the joke
4. Polish the joke to be under 100 characters

### `parallel_chain.py`
Demonstrates parallel execution of multiple LLM calls:
- Generates a joke, story, and poem simultaneously about the same topic
- Aggregates all outputs into a combined result

**Workflow Pattern:**
- Three parallel LLM calls start from the same node
- All results feed into an aggregator node
- Final combined output contains all three creative pieces

### `router_chain.py`
Shows conditional routing based on LLM decision:
- Uses an LLM router to determine which type of content to generate
- Routes to different nodes (story, joke, or poem) based on user input
- Demonstrates dynamic workflow routing

**Routing Logic:**
- Router node analyzes user input
- Decides whether to generate story, joke, or poem
- Routes to appropriate node based on decision

## Prerequisites

- Python 3.12 or higher
- OpenAI API key
- `uv` package manager (or pip)

## Setup Instructions

1. **Clone or navigate to the project directory:**
   ```bash
   cd simple_workflow
   ```

2. **Install dependencies using uv:**
   ```bash
   uv sync
   ```
   
   Or using pip:
   ```bash
   pip install -r requirements.txt
   ```
   
   Note: If using pip, you may need to create a `requirements.txt` from `pyproject.toml` dependencies.

3. **Set up environment variables:**
   
   Create a `.env` file in the project root:
   ```bash
   OPENAI_API_KEY=your_openai_api_key_here
   ```

## How to Run

### Run `main.py`
Demonstrates structured output and tool binding:
```bash
uv run python main.py
```
Or:
```bash
python main.py
```

**Expected Output:**
- Structured search query output with query, justification, and summary
- Tool call information for arithmetic operations

### Run `prompt_chaining.py`
Executes sequential joke generation workflow:
```bash
uv run python prompt_chaining.py
```
Or:
```bash
python prompt_chaining.py
```

**Note:** This script uses `IPython.display` for graph visualization. If running in a non-Jupyter environment, you may want to comment out the `display()` line or run it in a Jupyter notebook.

**Expected Output:**
- Initial joke
- Improved joke (if initial didn't pass check)
- Final polished joke (under 100 characters)

### Run `parallel_chain.py`
Runs parallel LLM calls and aggregates results:
```bash
uv run python parallel_chain.py
```
Or:
```bash
python parallel_chain.py
```

**Expected Output:**
- Combined output containing a story, joke, and poem about the specified topic

### Run `router_chain.py`
Demonstrates conditional routing workflow:
```bash
uv run python router_chain.py
```
Or:
```bash
python router_chain.py
```

**Note:** This script also uses `IPython.display` for graph visualization. Comment out the `display()` line if not running in Jupyter.

**Expected Output:**
- Output based on the routed decision (story, joke, or poem)

## Dependencies

- `langchain>=1.0.8` - LangChain framework
- `langgraph>=1.0.3` - LangGraph for building workflows
- `python-dotenv>=1.2.1` - Environment variable management
- `ipykernel>=7.1.0` - Jupyter kernel support (for graph visualization)

## Usage Examples

### Example 1: Basic Structured Output
```python
# From main.py
output = structured_llm.invoke("Nvidia Q4 earnings expectations 2025?")
print(output.search_query)
print(output.justification)
```

### Example 2: Prompt Chaining
```python
# From prompt_chaining.py
state = chain.invoke({"topic": "cats"})
print(state["final_joke"])
```

### Example 3: Parallel Execution
```python
# From parallel_chain.py
state = parallel_workflow.invoke({"topic": "cats"})
print(state["combined_output"])
```

### Example 4: Conditional Routing
```python
# From router_chain.py
state = router_workflow.invoke({"input": "Write me a joke about cats"})
print(state["output"])
```

## Notes

- All examples use `gpt-4o-mini` model. You can change this in each file by modifying the `ChatOpenAI` model parameter.
- Some scripts include graph visualization code that requires Jupyter/IPython. Comment out `display()` calls if running in a standard Python environment.
- Make sure your `.env` file is properly configured with a valid OpenAI API key.

## License

This is an educational project for learning LangGraph workflows.
