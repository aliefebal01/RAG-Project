import json
from pathlib import Path

import chromadb
from chromadb.utils.embedding_functions import SentenceTransformerEmbeddingFunction

SLIDES_FILE = Path(__file__).parent.parent / "data" / "slides.json"
CHROMA_DIR = Path(__file__).parent.parent / "data" / "chroma"
COLLECTION_NAME = "course_slides"
BATCH_SIZE = 100


def load_slides() -> list[dict]:
    with open(SLIDES_FILE, encoding="utf-8") as f:
        return json.load(f)


def doc_id(slide: dict) -> str:
    return f"{slide['filename']}::slide_{slide['slide_number']}"


def main():
    slides = [s for s in load_slides() if s["slide_text"].strip()]
    print(f"Loaded {len(slides)} non-empty slides")

    CHROMA_DIR.mkdir(parents=True, exist_ok=True)
    client = chromadb.PersistentClient(path=str(CHROMA_DIR))

    ef = SentenceTransformerEmbeddingFunction(model_name="all-MiniLM-L6-v2")
    collection = client.get_or_create_collection(
        name=COLLECTION_NAME,
        embedding_function=ef,
        metadata={"hnsw:space": "cosine"},
    )

    for i in range(0, len(slides), BATCH_SIZE):
        batch = slides[i : i + BATCH_SIZE]
        collection.upsert(
            ids=[doc_id(s) for s in batch],
            documents=[s["slide_text"] for s in batch],
            metadatas=[
                {
                    "filename": s["filename"],
                    "slide_number": s["slide_number"],
                    "slide_title": s["slide_title"] or "",
                }
                for s in batch
            ],
        )
        print(f"  Embedded {min(i + BATCH_SIZE, len(slides))}/{len(slides)}")

    print(f"\nDone. Collection '{COLLECTION_NAME}' → {collection.count()} documents")


if __name__ == "__main__":
    main()
