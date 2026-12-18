"""Out-of-office auto-reply written by the office cat."""

import os

ENTRY = (
    "Meow. My human is on vacation, so I, the office cat, am in charge. "
    "I've read your email, judged it, and sat on it; "
    "if it's urgent, bring tuna and I may lift one paw."
)


def validate(entry: str) -> None:
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= 200:
        raise ValueError("entry must be 1-200 characters")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
