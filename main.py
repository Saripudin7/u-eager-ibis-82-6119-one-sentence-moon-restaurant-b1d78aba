"""One-Sentence Moon Restaurant Review.

Writes a single-sentence restaurant review of the Moon to entry.txt.
Python standard library only; deterministic output.
"""

import os

ENTRY = (
    "The crater-view table was stunning, the regolith risotto gritty in a way "
    "the chef called terroir, and the $4,000 tap water still felt fair, "
    "because no restaurant on Earth serves dinner with that view."
)

MAX_CHARS = 240


def validate(text: str) -> None:
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")
    # Exactly one sentence: one terminal period, at the end, no other
    # sentence-ending punctuation.
    if not text.endswith("."):
        raise ValueError("entry must end with a period")
    if text.count(".") != 1:
        raise ValueError("entry must contain exactly one sentence")
    if any(c in text for c in "!?"):
        raise ValueError("entry must not contain '!' or '?'")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # must be valid UTF-8 text


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
