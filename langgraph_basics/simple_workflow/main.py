from dotenv import load_dotenv
import os
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, START, END
# Schema for structured output
from pydantic import BaseModel, Field


load_dotenv()

llm = ChatOpenAI(model="gpt-4o-mini")


class SearchQuery(BaseModel):
    search_query: str = Field(None, description="Query that is optimized web search.")
    justification: str = Field(
        None, description="Why this query is relevant to the user's request."
    )    
    summary: str = Field(
        None, description="Summary of the result search query."
    )

response = llm.invoke("Nvidia Q4 earnings expectations 2025")
#print(response.content)

# Augment the LLM with schema for structured output
structured_llm = llm.with_structured_output(SearchQuery)

# Invoke the augmented LLM
output = structured_llm.invoke("Nvidia Q4 earnings expectations 2025?")
print("--------------------------------")
print(output.search_query)
print("--------------------------------")
print(output.justification)
print("--------------------------------")
print(output.summary)


print ("--------------------------------TOOLS--------------------------------")

def  multiply(x: int, y: int) -> int:
    return x * y

def  addition(x: int, y: int) -> int:
    return x + y

# Augment the LLM with tools
llm_with_tools = llm.bind_tools([multiply, addition])

# Invoke the LLM with input that triggers the tool call
msg = llm_with_tools.invoke("What is 2 plus 3?")
print (msg.tool_calls)   



print ("--------------------------------Prompt chaining --------------------------------")