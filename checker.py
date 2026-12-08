import argparse
import json
import re
import unicodedata
from pathlib import Path


def statements(text):
    """Split prose and bullet lists into sentence-sized statements."""
    cleaned = re.sub(r"(?m)^\s*(?:[-*•]|\d+\.)\s+", "", text)
    return [
        part.strip()
        for part in re.split(r"(?<=[.!?])\s+|\n+|;", cleaned)
        if part.strip()
    ]


def normalized(text):
    """Keep internal punctuation, numbers, and negation intact."""
    text = unicodedata.normalize("NFKC", text).casefold()
    return " ".join(text.split()).rstrip(".!?")


def check(reference, answer):
    evidence = {}
    for sentence in statements(reference):
        evidence.setdefault(normalized(sentence), sentence)

    results = []
    for claim in statements(answer):
        source = evidence.get(normalized(claim))
        results.append({
            "claim": claim,
            "verdict": "supported" if source else "not_supported",
            "evidence": source,
        })
    return results


def main():
    parser = argparse.ArgumentParser(description="Check answer claims against policy text.")
    parser.add_argument("reference", type=Path)
    parser.add_argument("answer", type=Path)
    args = parser.parse_args()
    try:
        reference = args.reference.read_text(encoding="utf-8")
        answer = args.answer.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        parser.error(str(exc))
    if not statements(reference) or not statements(answer):
        parser.error("Both input files must contain text.")
    print(json.dumps(check(reference, answer), indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
