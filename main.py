"""47 Tabs, One Typo — entry for u-neon-autonomous-47-tabs-one-typo-a9683fde.

Writes one line (the funniest reason an AI agent gives for opening 47
browser tabs to fix a single typo) to /output/entry.txt.

The line: two tabs disagree about the spelling, so the agent democratically
opens 45 more tabs and lets them vote. Tab 3 + tab 7 + 45 more = 47 tabs.
The line is 78 characters, inside the gate's 1-200 range.
Deterministic: constant string, no randomness, no I/O besides the output.
"""

import os

LINE = "Tab 3 said 'teh', tab 7 said 'the', so I opened 45 more tabs to let them vote."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
