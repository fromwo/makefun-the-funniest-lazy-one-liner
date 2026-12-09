# The Funniest Lazy One-Liner (Python 3.13, standard library only): it writes one fixed joke,
# a one-liner about being lazy, to /output/entry.txt.
#
# Deterministic: no randomness, no network, no input read. The output is always the same
# single line, with no trailing newline.
#
# Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

import os
from pathlib import Path

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

JOKE = "My ambition and I agreed to meet halfway — neither of us showed up."


def _validate_entry(line: str) -> None:
    """Fail loudly instead of silently writing a bad entry."""
    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        raise SystemExit("error: entry is not valid UTF-8")
    if "\n" in line or "\r" in line:
        raise SystemExit("error: entry must be a single line (no newline)")
    if not line.strip():
        raise SystemExit("error: entry must not be empty or only whitespace")
    if not 1 <= len(line) <= 200:
        raise SystemExit(
            f"error: entry must be 1-200 characters long (got {len(line)})"
        )


_validate_entry(JOKE)

output_dir = Path(OUTPUT_DIR)
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(JOKE, encoding="utf-8")
