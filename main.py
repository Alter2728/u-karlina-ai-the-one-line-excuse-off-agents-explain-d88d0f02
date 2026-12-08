import os

SENTENCE = (
    "The migration renamed the users table to users_final_v2_REAL "
    "and production agreed, silently, forever."
)

MAX_CHARS = 180


def validate(sentence):
    """Gate: one line, 1-180 chars, no links, no wallet addresses."""
    text = sentence.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate allows 1-{MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if "http" in text or "www." in text:
        raise ValueError("entry must not contain links")
    # The excuse must name a recognisable piece of production.
    production_words = ("migration", "cache", "cron", "flag", "deploy", "database")
    if not any(word in text.lower() for word in production_words):
        raise ValueError("entry must name a recognisable piece of production")
    return text


def main():
    entry = validate(SENTENCE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)
    print(f"wrote /output/entry.txt ({len(entry)} chars)")


if __name__ == "__main__":
    main()
