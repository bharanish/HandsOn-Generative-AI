import os
from dotenv import load_dotenv
import asyncio
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent

load_dotenv()


GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
async def run_agent():
    client = MultiServerMCPClient(
        {
            "github": {
                "command" : "npx",
                "args" : [
                    "-y",
                    "@modelcontextprotocol/server-github"
                ],
                "env" : {
                    "GITHUB_PERSONAL_ACCESS_TOKEN": GITHUB_TOKEN
                },
                "transport" : "stdio"
            },
            "filesystem": {
            "command": "npx",
            "args": [
                "-y",
                "@modelcontextprotocol/server-filesystem",
                "/Users/bharanishkumar/GenerativeAI/Hands-On-Generative-AI"
            ],
            "transport": "stdio"
            }
        }
    )

    tools = await client.get_tools()
    agent = create_agent("openai:gpt-4o-mini", tools=tools)

    response = await agent.ainvoke({"messages": "What are all the files present in repository bharanish/Agentic-AI-System-Design and also list down the internal files in the directories if any?"})

    response = await agent.ainvoke({"messages": "Create a new file named 'new_file.txt' in the directory /Users/bharanishkumar/GenerativeAI/Hands-On-Generative-AI with the content 'Hello, World!'"})

    print(response["messages"][-1].content)

if __name__ == "__main__":
    asyncio.run(run_agent())
