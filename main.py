from typing import List

from dotenv import load_dotenv
load_dotenv()

from pydantic import BaseModel, Field
from langchain.agents import create_agent
from langchain.tools import tool
from langchain.messages import HumanMessage
from langchain_ollama import ChatOllama
from langchain_tavily import TavilySearch

class Source(BaseModel):
    """Schema for a source used by the agent"""

    url: str = Field(description="The URL Of the source")

class AgentResponse(BaseModel):
    """Schema for the agent Response"""

    answer: str = Field(description="The Agent's answer to the query")
    sources: List[Source] = Field(default_factory=list, description="List of sources used to generate the answer")



llm = ChatOllama(model='llama3.2')
tools = [TavilySearch()]
agent = create_agent(model=llm, tools=tools, response_format=AgentResponse)

def main():
    print("Hello from langchain-course!")
    result = agent.invoke({"messages": HumanMessage(content='Search for 3 job postings for an AI engineer using langchain in the bay area on linkedin and list their details')})
    print(result)

if __name__ == "__main__":
    main()
