import asyncio
import os

from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic
from langchain_mcp_adapters.tools import load_mcp_tools
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

load_dotenv()

llm = ChatAnthropic(model="claude-haiku-5-5", temperature=0.7, max_tokens_to_sample=1000)

MATH_SERVER_PATH = os.getenv(
    "MATH_SERVER_PATH",
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "servers", "math_server.py"),
)

stdio_server_params = StdioServerParameters(
    command="python",
    args=[MATH_SERVER_PATH],
)

async def main():
    print("LLM_MODEL:", os.getenv("LLM_MODEL"))
    async with stdio_client(stdio_server_params) as (read, write):
        async with ClientSession(read_stream = read, write_stream = write) as session:
            await session.initialize()
            print("Session initialized")
            tools = await session.list_tools()
            print("Tools loaded:", tools)


if __name__ == "__main__":
    asyncio.run(main())