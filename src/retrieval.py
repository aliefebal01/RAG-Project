from pathlib import Path

import chromadb
from chromadb.utils.embedding_functions import SentenceTransformerEmbeddingFunction

CHROMA_DIR = Path(__file__).parent.parent / "data" / "chroma"
COLLECTION_NAME = "course_slides"


def get_collection():
    client = chromadb.PersistentClient(path=str(CHROMA_DIR))
    ef = SentenceTransformerEmbeddingFunction(model_name="all-MiniLM-L6-v2")
    return client.get_collection(name=COLLECTION_NAME, embedding_function=ef)


def retrieve(question: str, top_k: int = 5) -> list[dict]:
    results = get_collection().query(
        query_texts=[question],
        n_results=top_k,
    )
    return [
        {
            "filename": results["metadatas"][0][i]["filename"],
            "slide_number": results["metadatas"][0][i]["slide_number"],
            "slide_title": results["metadatas"][0][i]["slide_title"],
            "slide_text": results["documents"][0][i],
            "distance": results["distances"][0][i],
        }
        for i in range(len(results["ids"][0]))
    ]
