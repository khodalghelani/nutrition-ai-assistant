from dataclasses import dataclass
import os


@dataclass(frozen=True)
class Settings:
    openai_api_key: str
    openai_default_model: str = "gpt-4.1-mini"
    chroma_path: str = "chroma"
    chroma_collection: str = "nutrition_db"

    @classmethod
    def from_env(cls) -> "Settings":
        api_key = os.getenv("OPENAI_API_KEY", "").strip()
        if not api_key:
            raise RuntimeError("OPENAI_API_KEY is required")

        return cls(
            openai_api_key=api_key,
            openai_default_model=os.getenv("OPENAI_DEFAULT_MODEL", "gpt-4.1-mini"),
            chroma_path=os.getenv("CHROMA_PATH", "chroma"),
            chroma_collection=os.getenv("CHROMA_COLLECTION", "nutrition_db"),
        )
