# RAG: Build, Break, Fix

A retrieval-augmented QA pipeline over SEC 10-K filings, built to be stress-tested:
two documented failure modes, one fixed with a cross-encoder reranker and before/after
Ragas scores.

## Stack
- Embeddings: Amazon Titan Text v1 (1536-dim) via Bedrock
- Vector store: ChromaDB (server mode, localhost:8005)
- LLM: Amazon Nova Pro via ChatBedrockConverse
- Eval: Ragas (context precision/recall, faithfulness, answer correctness)

## Quickstart
    cp .env.example .env
    pip install -r requirements.txt
    make up
    python -m src.download
    make ingest
    make query Q="What was Apple's total net sales?"
    make eval

For before/after numbers: set USE_RERANKER=false in .env, run make eval,
then set it back to true and run again.

## Notes
- Requires AWS credentials with Bedrock access (Titan + Nova Pro enabled).
- .env, data/, and chroma-data/ are gitignored.
