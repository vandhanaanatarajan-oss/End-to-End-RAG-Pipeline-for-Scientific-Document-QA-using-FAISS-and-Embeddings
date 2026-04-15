from __future__ import annotations

from app.rag import DiffusionNotesRAG


def main() -> None:
    rag = DiffusionNotesRAG()
    print("Diffusion Notes RAG ready. Type 'exit' to quit.\n")

    while True:
        question = input("Question: ").strip()
        if question.lower() in {"exit", "quit"}:
            break

        result = rag.ask(question)
        print("\nAnswer:\n")
        print(result["answer"])
        print("\nRetrieved chunks:\n")
        for src in result["sources"]:
            preview = src["text"][:220].replace("\n", " ")
            print(
                f"- {src['source']} | page {src['page']} | chunk {src['chunk_id']} | score={src['score']:.4f}"
            )
            print(f"  {preview}...")
        print()


if __name__ == "__main__":
    main()
