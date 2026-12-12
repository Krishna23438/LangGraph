from langgraph.graph import StateGraph, START
from typing import TypedDict, Annotated
from langchain_core.messages import BaseMessage, HumanMessage
from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph.message import add_messages
from langchain_core.tools import tool
from langgraph.types import interrupt , Command
from dotenv import load_dotenv
import requests
from langchain_groq import ChatGroq

load_dotenv()

# 1. LLM

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.7
)

# 2. Tools
@tool
def get_stock_price(symbol: str) -> dict:
  """
  Fetch latest stock price for a given symbol (e.g. 'AAPL', 'TSLA')
  using Alpha Vantage with API key in the URL.
  """