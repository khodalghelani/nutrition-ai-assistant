from src.nutrition_ai.tools import NutritionKnowledgeBase


def test_query_is_rejected_when_empty():
    class Collection:
        def query(self, **kwargs):
            raise AssertionError("query should not be called")

    knowledge_base = object.__new__(NutritionKnowledgeBase)
    knowledge_base._collection = Collection()

    assert knowledge_base.lookup("") == "No nutrition lookup query was provided."


def test_lookup_limits_result_count():
    class Collection:
        def query(self, query_texts, n_results):
            assert n_results == 10
            return {
                "documents": [["Apple"]],
                "metadatas": [[{"food_item": "apple", "calories_per_100g": 52, "food_category": "fruit"}]],
            }

    knowledge_base = object.__new__(NutritionKnowledgeBase)
    knowledge_base._collection = Collection()

    result = knowledge_base.lookup("apple", max_results=100)

    assert "Apple (Fruit): 52 calories per 100g" in result
