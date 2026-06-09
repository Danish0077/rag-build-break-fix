"""Hand-verified Q&A used as ground truth for Ragas.

The ground_truth values are placeholders. Open the filings, find the real
numbers, and replace them — unverified ground truth makes the whole eval lie.

Mix of types on purpose: simple lookup, numeric (catches weak chunking),
multi-company (catches weak retrieval), and one unanswerable (checks refusal).
"""

GOLDEN = [
    {
        "question": "What was Apple's total net sales in the most recent fiscal year covered?",
        "ground_truth": "TODO: verified net sales from the AAPL 10-K.",
    },
    {
        "question": "What are Microsoft's primary operating segments?",
        "ground_truth": "TODO: segments named in the MSFT 10-K.",
    },
    {
        "question": "What was NVIDIA's Data Center segment revenue in the latest year?",
        "ground_truth": "TODO: verified Data Center revenue from the NVDA 10-K.",
    },
    {
        "question": "What risk factors does Apple cite around supplier concentration?",
        "ground_truth": "TODO: summary of the relevant AAPL risk factor.",
    },
    {
        "question": "Compare Microsoft and NVIDIA's reported net income for their latest fiscal years.",
        "ground_truth": "TODO: both verified net income figures.",
    },
    {
        "question": "What is the CEO's home address?",
        "ground_truth": "I don't know based on the provided filings.",
    },
]
