from pathlib import Path

line = "Sorry I'm late — my key snapped in the front door, so I climbed out the window and apologised to the hedge."
assert 1 <= len(line) <= 140

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(line, encoding="utf-8")
