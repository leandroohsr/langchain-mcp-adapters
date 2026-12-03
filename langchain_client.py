import asyncio

from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic
from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent

load_dotenv()

llm = ChatAnthropic(model="claude-haiku-5-5", temperature=0.7, max_tokens_to_sample=1000)

async def main():
    client = MultiServerMCPClient(
        servers=[
            "http://localhost:8000",
            "http://localhost:8001",
        ],
        llm=llm,
    )

    agent = create_react_agent(client=client, llm=llm)

    result = await agent.arun("What is the weather in New York and add 5 and 10?")
    print(result)