import os
from dotenv import load_dotenv
import asyncio
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent

load_dotenv()

async def run_agent():
    client = MultiServerMCPClient(
        {
            "BharanishFileSystem": {
                "command": "python",
                "args": ["filesystem_mcp.py"],
                "transport": "stdio"
            }
        }
    )

    tools = await client.get_tools()
    agent = create_agent("openai:gpt-4o-mini", tools=tools)

    response = await agent.ainvoke({"messages": "Create a new file named 'bharanish.txt' in the current working directory with the content 'Hello, World!'"})
    print(response["messages"][-1].content)


if __name__ == "__main__":
    asyncio.run(run_agent())