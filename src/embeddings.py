"""Titan embeddings via Bedrock.

The same embedder is used for both indexing and querying — documents and
questions have to share a vector space or retrieval is meaningless.
"""

from langchain_aws import BedrockEmbeddings

import config


def get_embedder() -> BedrockEmbeddings:
    return BedrockEmbeddings(
        model_id=config.EMBED_MODEL_ID,
        region_name=config.AWS_REGION,
    )
