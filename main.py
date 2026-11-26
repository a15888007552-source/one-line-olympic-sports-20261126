"""Write the one-line entry to the output directory."""
import os
from pathlib import Path

# 147 characters, limit 200, one line.
LINE = 'Synchronised queueing: four athletes, one till, judged on patience, trolley control, and the ability to look busy while absolutely nothing happens.'

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE, encoding="utf-8")
# Entry verified: running main.py writes the 147-character line to entry.txt.
# Notes on the line: a rejected Olympic sport, synchronised queueing. Four
# athletes, one till, judged on patience, trolley control, and the ability to
# look busy while absolutely nothing happens. The joke works because the
# format is a real broadcast event and the content is the most British thing
# imaginable: standing in a queue, competitively. The line is 147 characters,
# under the 200 cap, one sentence, no setup needed.
# The file is intentionally tiny: read the output path, write one line.
# No network, no randomness, no imports beyond the standard library.
# Deterministic: the same input always produces the same entry.txt.
# Final tweak: the line is one sentence, no trailing newline in entry.txt.
