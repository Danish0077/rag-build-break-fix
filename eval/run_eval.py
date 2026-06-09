"""Ragas eval. Both the judge LLM and embeddings run on Bedrock, so there's no
OpenAI dependency.

Before/after: set USE_RERANKER=false in .env and run, then set it true and run.

Ragas changes its API between versions. If the metric imports fail, check
`pip show ragas` and adjust the names — the flow doesn't change.
"""

from datasets import Dataset
from ragas import evaluate
from ragas.embeddings import LangchainEmbeddingsWrapper
from ragas.llms import LangchainLLMWrapper
from ragas.metrics import (
    answer_correctness,
    context_precision,
    context_recall,
    faithfulness,
)

import config
from eval.golden_set import GOLDEN
from src.embeddings import get_embedder
from src.llm import get_llm
from src.rag import answer

METRICS = [context_precision, context_recall, faithfulness, answer_correctness]


def build_dataset() -> Dataset:
    rows = {"question": [], "answer": [], "contexts": [], "ground_truth": []}
    for case in GOLDEN:
        result = answer(case["question"])
        rows["question"].append(case["question"])
        rows["answer"].append(result["answer"])
        rows["contexts"].append(result["contexts"])
        rows["ground_truth"].append(case["ground_truth"])
    return Dataset.from_dict(rows)


def main():
    scores = evaluate(
        build_dataset(),
        metrics=METRICS,
        llm=LangchainLLMWrapper(get_llm()),
        embeddings=LangchainEmbeddingsWrapper(get_embedder()),
    )
    print(f"\nUSE_RERANKER={config.USE_RERANKER}")
    print(scores)


if __name__ == "__main__":
    main()
