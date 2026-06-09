"""Read corpus from data/, chunk it, embed with Titan, index into Chroma.

Note: chunking is character-based, so it has no idea where a table starts or
ends. That's a known weakness (Failure Mode B) and it's documented, not hidden.
"""

from pathlib import Path

from bs4 import BeautifulSoup
from langchain_text_splitters import RecursiveCharacterTextSplitter

import config
from src.embeddings import get_embedder
from src.vectorstore import get_client, get_collection

DATA_DIR = Path("data")
TEXT_SUFFIXES = {".html", ".htm", ".txt"}
BATCH_SIZE = 200


def read_text(path: Path) -> str:
    raw = path.read_text(encoding="utf-8", errors="ignore")
    if path.suffix.lower() in {".html", ".htm"}:
        return BeautifulSoup(raw, "lxml").get_text(separator=" ")
    return raw


def load_chunks():
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=config.CHUNK_SIZE,
        chunk_overlap=config.CHUNK_OVERLAP,
    )

    chunks, metadatas, ids = [], [], []
    for path in sorted(DATA_DIR.glob("*")):
        if path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        for i, piece in enumerate(splitter.split_text(read_text(path))):
            chunks.append(piece)
            metadatas.append({"source": path.name, "chunk": i})
            ids.append(f"{path.stem}-{i}")

    return chunks, metadatas, ids


def main():
    chunks, metadatas, ids = load_chunks()
    if not chunks:
        raise SystemExit(
            "data/ is empty. Run `python -m src.download` or drop 10-K html files in data/."
        )

    print(f"Embedding {len(chunks)} chunks...")
    vectors = get_embedder().embed_documents(chunks)

    collection = get_collection(get_client())
    for start in range(0, len(chunks), BATCH_SIZE):
        end = start + BATCH_SIZE
        collection.add(
            ids=ids[start:end],
            documents=chunks[start:end],
            embeddings=vectors[start:end],
            metadatas=metadatas[start:end],
        )

    print(f"Indexed {len(chunks)} chunks into '{config.COLLECTION_NAME}'.")


if __name__ == "__main__":
    main()
