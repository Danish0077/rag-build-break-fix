"""Retrieval: dense search for recall, cross-encoder rerank for precision.

Dense similarity ranks on 'looks similar', which is exactly why it confuses
2023 with 2022. The reranker reads (query, chunk) together and fixes that.
"""

from functools import lru_cache

from sentence_transformers import CrossEncoder

import config
from src.embeddings import get_embedder
from src.vectorstore import get_client, get_collection


@lru_cache(maxsize=1)
def _reranker() -> CrossEncoder:
    return CrossEncoder(config.RERANKER_MODEL)


def retrieve(query: str, top_k=None, rerank_top_n=None, use_reranker=None):
    top_k = top_k or config.TOP_K
    rerank_top_n = rerank_top_n or config.RERANK_TOP_N
    use_reranker = config.USE_RERANKER if use_reranker is None else use_reranker

    query_vec = get_embedder().embed_query(query)
    collection = get_collection(get_client())
    result = collection.query(query_embeddings=[query_vec], n_results=top_k)

    candidates = list(zip(result["documents"][0], result["metadatas"][0]))

    if use_reranker and candidates:
        scores = _reranker().predict([[query, doc] for doc, _ in candidates])
        candidates = [
            c for c, _ in sorted(zip(candidates, scores), key=lambda x: x[1], reverse=True)
        ]

    return candidates[:rerank_top_n]
