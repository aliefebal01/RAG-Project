import os
import sys

from src.pipeline import ask


def print_response(response, question: str) -> None:
    width = 70
    print("\n" + "=" * width)
    print(f"Q: {question}")
    print("=" * width)

    print(f"\nA: {response.answer}")

    confidence_pct = int(response.confidence * 100)
    if response.confidence >= 0.7:
        bar = "█" * (confidence_pct // 10) + "░" * (10 - confidence_pct // 10)
        level = "HIGH"
    elif response.confidence >= 0.4:
        bar = "█" * (confidence_pct // 10) + "░" * (10 - confidence_pct // 10)
        level = "MEDIUM"
    else:
        bar = "█" * (confidence_pct // 10) + "░" * (10 - confidence_pct // 10)
        level = "LOW"

    print(f"\nConfidence: [{bar}] {confidence_pct}% ({level})")
    print(f"Reason    : {response.confidence_reason}")

    if response.sources:
        print("\nSources:")
        for s in response.sources:
            title = s.slide_title if s.slide_title else "No title"
            print(f"  • {s.filename} — Slide {s.slide_number}: {title}")

    print("=" * width + "\n")


def main() -> None:
    if not os.getenv("ANTHROPIC_API_KEY"):
        print("Error: ANTHROPIC_API_KEY not set. Copy .env.example to .env and add your key.")
        sys.exit(1)

    print("RAG Q&A — Course Slides")
    print("Type your question and press Enter. Type 'exit' to quit.\n")

    while True:
        try:
            question = input("Question: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nBye!")
            break

        if not question:
            continue
        if question.lower() in {"exit", "quit", "q"}:
            print("Bye!")
            break

        print("Retrieving and generating answer...")
        try:
            response = ask(question)
            print_response(response, question)
        except Exception as e:
            print(f"Error: {e}\n")


if __name__ == "__main__":
    main()
