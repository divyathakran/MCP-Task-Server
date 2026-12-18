import os

from dotenv import load_dotenv

from fastmcp import Client, FastMCP
from langchain.agents import create_agent
from langchain.mcp import MCPAdapter

load_dotenv()

print("Imports OK")

key = os.getenv("OPENAI_API_KEY")
print("OPENAI_API_KEY found:", bool(key))
if key:
    print("Key starts with:", key[:3] + "...")