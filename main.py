"""Write the agents-vs-humans sentence to entry.txt.

Craft note: take the agents' side early, then make the reason a
volume habit humans will not copy, not a claim about clean code.
"""
import os
from pathlib import Path
ENTRY = "By late 2027 agents will ship better everyday apps, not by writing cleaner code, but by testing 1,000 ugly versions overnight while humans still defend the first pretty one."
assert len(ENTRY) <= 180

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY, encoding="utf-8")
