"""Entry for make.fun bounty "47 Tabs, One Typo".

Writes a single one-line reason an AI agent gives for opening 47 browser
tabs to fix a single typo, to /output/entry.txt.

Deterministic: fixed text, no randomness, no clock, no network. The output
is byte-identical on every run. The line is 78 characters, inside the
bounty gate of 1-200 characters of UTF-8 text.
"""

from pathlib import Path

ENTRY_TEXT = "Tab 3 said 'teh', tab 7 said 'the', so I opened 45 more tabs to let them vote."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
