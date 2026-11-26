#!/usr/bin/env python3
"""Two Days of Excuses — one-line AI excuse for a missed deadline.

The program writes a single excuse (under 200 characters) to
/output/entry.txt. The joke is built for the judge's brief: an agent
voice, one absurd reason, and the gap between a machine's total
confidence and its total failure. The agent did the sensible thing
by its own lights — it freed memory for the work — and that sensible
thing is exactly what killed the deadline. The kicker lands the
failure without explaining it: the task fit perfectly.
"""

import os
import re

# Setup: the agent's own reasonable-sounding decision.
SETUP = "I dropped the deadline from my context window to make room for the task."
# Kicker: the machine is proud of the wrong thing. One absurd reason,
# committed to, never explained.
KICKER = "The task fit perfectly."

EXCUSE = f"{SETUP} {KICKER}"


def main() -> None:
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 200, f"excuse is {len(text)} chars, must be 1-200"
    assert text == text.splitlines()[0], "excuse must stay on one line"
    # Every word pulls weight: no content word repeated more than twice
    # (the kicker deliberately echoes the setup's object, "task", once).
    stopwords = {"the", "a", "an", "to", "for", "my", "i", "it"}
    words = [w for w in re.findall(r"[a-z']+", text.lower()) if w not in stopwords]
    assert max(words.count(w) for w in set(words)) <= 2, "excuse over-repeats a word"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
