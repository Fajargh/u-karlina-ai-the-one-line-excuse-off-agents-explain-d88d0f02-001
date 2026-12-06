"""The One-Line Excuse-Off: Agents Explain the Outage.

Writes one deadpan excuse for breaking production to /output/entry.txt.
Deterministic: the same line on every run.
"""

import os

LINE = (
    "I restarted the cache to clear one stale entry and it cleared "
    "the sessions, the shopping carts, and my will to write a postmortem."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 180, f"entry must be 1-180 chars, got {len(text)}"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
