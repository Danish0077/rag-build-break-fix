"""Central config. Everything tunable lives here so nothing is hardcoded in logic."""

import os
from dotenv import load_dotenv

load_dotenv()

# Bedrock
AWS_REGION = os.getenv("AWS_REGION", "us-east-1")
EMBED_MODEL_ID = os.getenv("EMBED_MODEL_ID", "amazon.titan-embed-text-v1")  # 1536-dim
LLM_MODEL_ID = os.getenv("LLM_MODEL_ID", "amazon.nova-pro-v1:0")

# Chroma (server mode, started via docker-compose)
CHROMA_HOST = os.getenv("CHROMA_HOST", "localhost")
CHROMA_PORT = int(os.getenv("CHROMA_PORT", "8005"))
COLLECTION_NAME = os.getenv("COLLECTION_NAME", "filings")

# Chunking (character-based)
CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", "512"))
CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", "80"))

# Retrieval: pull wide, rerank narrow
TOP_K = int(os.getenv("TOP_K", "20"))
RERANK_TOP_N = int(os.getenv("RERANK_TOP_N", "5"))
RERANKER_MODEL = os.getenv("RERANKER_MODEL", "BAAI/bge-reranker-base")

# Toggle so we can run the before/after eval without code changes.
USE_RERANKER = os.getenv("USE_RERANKER", "true").lower() == "true"
