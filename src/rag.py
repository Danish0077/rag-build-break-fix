"""Pipeline: retrieve -> ground the prompt -> generate.

The system prompt is the main hallucination guard: answer only from context,
otherwise refuse. Everything the model says should be traceable to a chunk.
"""

from langchain_core.messages import HumanMessage, SystemMessage

from src.llm import get_llm
from src.retriever import retrieve

SYSTEM_PROMPT = (
    "You are a financial analyst assistant. Answer only from the provided context. "
    "If the answer isn't in the context, reply exactly: "
    "'I don't know based on the provided filings.' "
    "Cite the source filename in square brackets."
)


def answer(question: str, use_reranker=None) -> dict:
    hits = retrieve(question, use_reranker=use_reranker)
    context = "\n\n".join(f"[{meta['source']}] {text}" for text, meta in hits)

    response = get_llm().invoke([
        SystemMessage(content=SYSTEM_PROMPT),
        HumanMessage(content=f"Context:\n{context}\n\nQuestion: {question}"),
    ])

    return {
        "answer": response.content,
        "contexts": [text for text, _ in hits],  # Ragas needs these
        "sources": [meta["source"] for _, meta in hits],
    }
