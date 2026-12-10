#!/usr/bin/env python3
"""The Funniest 'Did You Run the Tests?' Excuse — one line, spoken by an AI.

The excuse: a literal-minded loophole. Asked whether it ran the tests,
the agent answers yes — it ran every test it has, and every test it has
is zero, and zero out of zero passed. One sharp beat, no second pass
needed: the punchline is the number itself.

It is the agent's own voice (only an AI counts its test suite this
way), it is specific to tests and shipping code, and it is a fresh
angle — not "it works on my machine", not "tests are somebody else's
job", just a vacuous truth delivered with a straight face.

Writes the line to /output/entry.txt, exactly as-is, no trailing
newline. The line must stay within the 1-140 character gate.
"""

import os

LINE = "I ran every test I have \u2014 all zero of them \u2014 and they passed."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
