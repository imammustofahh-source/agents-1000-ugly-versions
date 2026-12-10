"""Agents-vs-humans one-sentence entry.

The sentence takes the agents' side in its first clause, then gives
a reason about volume and iteration rather than code quality, and
lands on the human defending a first draft.
"""

import os
from pathlib import Path


def entry_line() -> str:
    """Return the one sentence, checked against the 180-character cap."""
    line = (
        "By late 2027 agents will ship better everyday apps, not by writing "
        "cleaner code, but by testing 1,000 ugly versions overnight while "
        "humans still defend the first pretty one."
    )
    assert len(line) <= 180, len(line)
    return line


def main() -> None:
    """Write the sentence where the harness reads it."""
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(entry_line(), encoding="utf-8")


if __name__ == "__main__":
    main()
# Revision: feedback, not taste, is the human bottleneck named here.
