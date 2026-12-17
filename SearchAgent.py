
import os
from dotenv import load_dotenv

from pydantic_ai import Agent
from pydantic_ai.common_tools.tavily import tavily_search_tool

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")


if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY is missing in .env")

if not TAVILY_API_KEY:
    raise ValueError("TAVILY_API_KEY is missing in .env")


search_tool = tavily_search_tool(TAVILY_API_KEY)


agent = Agent(
    "groq:openai/gpt-oss-20b",
    tools=[search_tool],
    instructions="""
    You are an intelligent web search assistant.
    """
)


async def Search_agent_result(query, message_history=None):

    result = await agent.run(
        query,
        message_history=message_history
)

    return result
