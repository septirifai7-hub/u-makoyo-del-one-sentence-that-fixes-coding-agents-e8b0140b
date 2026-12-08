"""Paste the Test Output.

Craft: the line closes the verification loop coding agents skip most.
It demands the failing test plus its nearest neighbours (catching silent
regressions), requires the exact output as evidence rather than a claim,
and gives an honest escape hatch -- admit you cannot run it -- instead
of letting the agent guess. Paste-ready as a system prompt unchanged.
"""

import os
from pathlib import Path

ENTRY = (
    "Before claiming done, run the failing test you fixed plus its nearest "
    "neighbours and paste the exact output; if you cannot run it, say so "
    "instead of guessing."
)
MAX_CHARS = 200


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    assert "\n" not in ENTRY
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


def _entry_ready() -> bool:
    """Final gate sanity: non-empty entry text before it is written out."""
    return bool(ENTRY.strip())


if __name__ == "__main__":
    assert _entry_ready()
    main()
