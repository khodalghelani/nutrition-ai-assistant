from pathlib import Path
import os

import chromadb
from agents import Agent, function_tool


CHROMA_PATH = Path(__file__).resolve().parents[2] / "chroma"

chroma_client = chromadb.PersistentClient(path=str(CHROMA_PATH))
try:
    nutrition_db = chroma_client.get_collection(name="nutrition_db")
except Exception:
    nutrition_db = None


@function_tool
def calorie_lookup_tool(query: str, max_results: int = 3) -> str:
    """Look up calorie and category information for a food item."""
    if nutrition_db is None:
        return "The nutrition database is unavailable."

    limit = max(1, min(max_results, 10))
    results = nutrition_db.query(query_texts=[query], n_results=limit)
    documents = results.get("documents", [[]])[0]
    metadatas = results.get("metadatas", [[]])[0]

    if not documents:
        return f"No nutrition information found for: {query}"

    formatted = []
    for document, metadata in zip(documents, metadatas):
        food_item = str(metadata.get("food_item", document)).title()
        calories = metadata.get("calories_per_100g", "unknown")
        category = str(metadata.get("food_category", "unknown")).title()
        formatted.append(f"{food_item} ({category}): {calories} calories per 100g")

    return "Nutrition Information:\n" + "\n".join(formatted)


nutrition_agent = Agent(
    name="Nutrition Assistant",
    instructions="""
    You are a concise, helpful nutrition assistant.

    Use calorie_lookup_tool whenever the user asks for calorie or nutritional facts.
    Prefer evidence from the local nutrition database over prior knowledge.
    When the tool returns food data, present each result as a compact markdown nutrition card:
    ### Food name
    **Calories:** value per 100 g  ·  **Category:** category
    Add a one-sentence context note if useful. If a value is unavailable, say so; never infer or invent protein, carbs, fat, or serving values that the tool did not return.
    Clearly state uncertainty and provide general food information only, not medical diagnosis.
    Recommend consulting a qualified healthcare professional for medical nutrition decisions.
    """,
    model=os.getenv("OPENAI_DEFAULT_MODEL", "gpt-4.1-mini"),
    tools=[calorie_lookup_tool],
)
