"""LLM agent that chooses which travel tool to call."""
from langchain.agents import create_agent
from langchain_core.tools import tool
from langchain_groq import ChatGroq

from .filters import filter_flights, filter_hotels
from .rag import retrieve_places

MODEL = "openai/gpt-oss-120b"

SYSTEM_PROMPT = """You are a travel planner for Indian cities.
Use the tools for every place, hotel and flight; never invent them or their prices.
If origin, destination or trip length is missing, ask for it.
If a tool returns nothing, say so and suggest relaxing a filter.
Reply with: a day-by-day itinerary, flight options (both directions),
hotel options, and an estimated total in INR with its assumptions.
State that hotel and flight data are sample data."""


@tool
def search_places(city: str, interests: str) -> list[str]:
    """Find tourist places in a city that match the traveller's interests."""
    return retrieve_places(city, interests)


@tool
def search_hotels(city: str, max_price: float | None = None, min_stars: int = 1) -> list[dict]:
    """Find hotels by city, maximum price per night (INR) and minimum star rating."""
    return filter_hotels(city, max_price, min_stars)


@tool
def search_flights(origin: str, destination: str, max_price: float | None = None) -> list[dict]:
    """Find one-way flights between two cities, optionally under a maximum price (INR)."""
    return filter_flights(origin, destination, max_price)


def build_agent(api_key: str):
    llm = ChatGroq(model=MODEL, api_key=api_key, temperature=0.2, max_retries=2)
    return create_agent(llm, [search_places, search_hotels, search_flights],
                        system_prompt=SYSTEM_PROMPT)
