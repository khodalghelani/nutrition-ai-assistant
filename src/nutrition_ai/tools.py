from pathlib import Path

import chromadb


class NutritionKnowledgeBase:
    def __init__(self, path: str, collection_name: str) -> None:
        database_path = Path(path)
        if not database_path.exists():
            raise RuntimeError(f"Nutrition database not found: {database_path}")

        client = chromadb.PersistentClient(path=str(database_path))
        self._collection = client.get_collection(name=collection_name)

    def lookup(self, query: str, max_results: int = 3) -> str:
        if not query.strip():
            return "No nutrition lookup query was provided."

        limit = max(1, min(max_results, 10))
        results = self._collection.query(query_texts=[query], n_results=limit)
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
