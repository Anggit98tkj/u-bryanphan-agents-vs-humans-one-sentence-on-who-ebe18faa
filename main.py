"""Entry for make.fun: Agents vs Humans: One Sentence on Who Ships Better Apps.

Writes one sentence answering whether AI agents or humans will ship
better everyday apps by the end of 2027, and why, to /output/entry.txt.
The sentence argues agents win: they turn an idea into a tested app
overnight, while human teams are still scheduling the kickoff meeting.
"""

import os

ENTRY = (
    "Agents will ship better everyday apps by the end of 2027, because "
    "they turn an idea into a tested app overnight while human teams are "
    "still scheduling the kickoff meeting."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180, f"entry is {len(text)} chars, must be 1-180"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
