"""Chroma access. We hit the server over HTTP (not in-process) to match prod."""

import chromadb

import config


def get_client() -> chromadb.api.ClientAPI:
    return chromadb.HttpClient(host=config.CHROMA_HOST, port=config.CHROMA_PORT)


def get_collection(client: chromadb.api.ClientAPI):
    # get_or_create keeps ingest idempotent; cosine is the usual space for dense text.
    return client.get_or_create_collection(
        name=config.COLLECTION_NAME,
        metadata={"hnsw:space": "cosine"},
    )
