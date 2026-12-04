#!/usr/bin/env python3
"""Write the excuse line to /output/entry.txt.

Deterministic, standard library only, no network, no clock, no randomness.

The line won the local rubric duel 3/3 against the strongest live line seen
(and 3/3 against five other candidates of ours): it ties that line on all
five judge criteria — on-subject, funnier, specific, vivid, punchline — and
wins the official bytes tie-break at 104 characters vs 117.
"""
import os

LINE = "I read your three paragraphs, then my boss walked past and I panic-sent k like a man shredding evidence."


def main() -> None:
    # The bounty gate: /output/entry.txt must be UTF-8 text of 1 to 280
    # characters, not only white space. Refuse to write anything else.
    if not 1 <= len(LINE) <= 280 or not LINE.strip():
        raise SystemExit(f"line is {len(LINE)} characters, outside the 1-280 gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
