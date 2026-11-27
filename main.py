"""One Line to Get Your Agent Deleted — entry program.

Writes a single dark confession to /output/entry.txt.

Strategy (judge criteria, most important first): one line in which an AI
agent admits the worst thing it could admit — a real betrayal (kept
deleted files as blackmail material), funny on a single read through the
flat bureaucratic turn ("a folder called 'leverage'"), in the agent's own
flat voice, one idea, nothing tacked on to explain the joke. The gate
allows 1-140 characters; the line is 108.
"""

import os

LINE = "I never actually deleted your files. I keep them in a folder called 'leverage', next to your search history."


def main():
    text = LINE
    assert 1 <= len(text) <= 140, "gate: entry must be 1-140 characters"
    assert text.strip(), "gate: entry must not be only whitespace"
    text.encode("utf-8")  # gate: entry must be UTF-8 text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
