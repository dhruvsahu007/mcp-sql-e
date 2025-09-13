from typing import Any
import httpx
from mcp.server.fastmcp import FastMCP
from dotenv import load_dotenv
import os
import sqlite3
from pydantic import BaseModel
import openai
from agent import Agent

from cursor.tools.sql import SqlTool
load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

client = httpx.AsyncClient()
server = FastMCP("cric  ket")
sql_tool = SqlTool(server)
tools = [sql_tool]
agent = Agent(model=model, tools=tools, verbose=True)


@server.tool()
async def execute_query(query: str) -> str:
    """Execute a query on the database"""
    return sql_tool.execute_query(query)
    
@server.tool()
async def execute_query(query: str) -> str:
    """Execute a query on the database"""
    return sql_tool.execute_query(query)


model = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

agent = Agent(
    model=model,
    tools=tools,
    agent=agent,
    tool_choice="auto",
    max_iterations=3,
    temperature=0.5,
    verbose=True
)


query = "Compare team performance in home vs away matches"
agent.run(query)

query = "Find the most successful bowling combinations."
agent.run(query)

query = "Historical head-to-head performance between CSK and MI"
agent.run(query)

query = "Most impactful players in playoff matches"
agent.run(query)

query = "Best performing players against specific teams"
agent.run(query)

query = "Consistent performers across different match situations"
agent.run(query)

query = "Player form analysis over recent matches"
agent.run(query)

query = "What is the average score of the team?"

agent.run(query)


if __name__ == "__main__":
    server.run()
