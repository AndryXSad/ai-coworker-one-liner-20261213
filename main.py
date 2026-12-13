"""AI Coworker One-Liner Sprint entry.

Design: skip the familiar hallucination/confidence jokes and use a
workplace-promotion frame instead. The setup grants the AI coworker
seniority; the payoff reframes breaking production as senior-level
"architecture", with the punchline word saved for last. Chosen from a
local tournament of ten original candidates for freshness, brevity,
and first-pass clarity inside the 120-character gate.
"""

import os
from pathlib import Path

# Two beats: the promotion, then breakage rebranded as architecture.
LINE = (
    "I promoted my AI coworker to senior: now it breaks production "
    "and calls it architecture."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 120 characters, one line only.
    assert 1 <= len(LINE) <= 120 and "\n" not in LINE, len(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
