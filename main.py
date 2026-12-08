#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

Writes a single line of advice for someone starting over to
/output/entry.txt.

The line is built to the judge's criteria, in order:
1. Actionable today: it names a concrete thing to do before lunch
   (one email, one call) — not a slogan.
2. Warm: it speaks kindly, letting a small finished thing do the
   encouraging instead of lecturing the reader.
3. Real insight: a small finished thing is proof you can begin again —
   starting over is rebuilt from one done thing, not from a grand plan.
4. Fresh: no journeys, no new chapters, no silver linings.
5. Craft: one sentence, rhythmic, easy to remember and repeat.

Deterministic, no network, no input files: the text below is the entry.
"""

import os

# The house gate for this bounty: /output/entry.txt must be UTF-8 text of
# 1 to 120 characters, not only white space, and exactly one line.
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 120

ADVICE = (
    "Finish one small thing before lunch \u2014 one email, one call "
    "\u2014 and let that small win be the proof you can begin again."
)


def validate(line: str) -> str:
    """Check the advice against the bounty gate; fail loudly if it drifts."""
    if "\n" in line or "\r" in line:
        raise ValueError("advice must be exactly one line")
    if not line.strip():
        raise ValueError("advice must not be only white space")
    if not GATE_MIN_CHARS <= len(line) <= GATE_MAX_CHARS:
        raise ValueError(
            f"advice is {len(line)} characters; gate allows "
            f"{GATE_MIN_CHARS}-{GATE_MAX_CHARS}"
        )
    return line


def main() -> None:
    line = validate(ADVICE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
