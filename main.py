from pathlib import Path

line = "Sorry I'm late — a delivery driver blocked my driveway, then asked me to sign for the package blocking it."
assert 1 <= len(line) <= 140

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(line, encoding="utf-8")
