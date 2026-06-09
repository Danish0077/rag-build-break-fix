"""Quick terminal query: python cli.py "What was Apple's net sales?" """

import sys

from src.rag import answer

if __name__ == "__main__":
    question = " ".join(sys.argv[1:]) or input("Question: ")
    result = answer(question)
    print("\n" + result["answer"])
    print("\nSources:", result["sources"])
