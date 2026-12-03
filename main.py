import asyncio
import os

from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic
from langchain_mcp_adapters.tools import load_mcp_tools
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

load_dotenv()

llm = ChatAnthropic(model="claude-haiku-5-5", temperature=0.7, max_tokens_to_sample=1000)

WEATHER_SERVER_PATH = os.getenv(
    "WEATHER_SERVER_PATH",
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "servers", "weather_server.py"),
)

stdio_server_params = StdioServerParameters(
    command=["python"],
    args=[WEATHER_SERVER_PATH],
)

async def main():
    print("LLM_MODEL:", os.getenv("LLM_MODEL"))