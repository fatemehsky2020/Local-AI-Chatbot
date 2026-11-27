
from pathlib import Path
import re

KNOWLEDGE_DIR = Path(__file__).resolve().parent.parent / "knowledge"


def load_knowledge():
    documents = []

    for file_path in KNOWLEDGE_DIR.glob("*.txt"):
        content = file_path.read_text(encoding="utf-8")

        documents.append({
            "source": file_path.name,
            "content": content
        })

    return documents


def search_knowledge(question, top_k=3):
    documents = load_knowledge()

    question_words = set(
        re.findall(r"\w+", question.lower())
    )

    results = []

    for document in documents:
        content = document["content"]

        chunks = [
            chunk.strip()
            for chunk in content.split("\n\n")
            if chunk.strip()
        ]

        for chunk in chunks:
            chunk_words = set(
                re.findall(r"\w+", chunk.lower())
            )

            score = len(question_words & chunk_words)

            if score > 0:
                results.append({
                    "source": document["source"],
                    "content": chunk,
                    "score": score
                })

    results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return results[:top_k]


def get_context(question):
    results = search_knowledge(question)

    if not results:
        return "No relevant information was found in the knowledge base."

    context = ""

    for result in results:
        context += (
            f"\nSource: {result['source']}\n"
            f"{result['content']}\n"
        )

    return context
