"""Semantic retrieval of tourist places with ChromaDB + HuggingFace embeddings."""
from functools import lru_cache
from pathlib import Path

import pandas as pd
from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings

DATA = Path(__file__).resolve().parent.parent / "data"


@lru_cache(maxsize=1)
def get_store() -> Chroma:
    """Build an in-memory index once per process."""
    rows = pd.read_csv(DATA / "places.csv").to_dict("records")
    docs = [Document(page_content=f"{r['name']} ({r['category']}) in {r['city']}: {r['description']}",
                     metadata={"city": r["city"].lower()}) for r in rows]
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    return Chroma.from_documents(docs, embeddings, collection_name="places")


def retrieve_places(city: str, interests: str, k: int = 5) -> list[str]:
    hits = get_store().similarity_search(interests, k=k, filter={"city": city.strip().lower()})
    return [d.page_content for d in hits]
