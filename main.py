from pathlib import Path

line = "Sorry I'm late — my toddler hid one shoe, then helped me look everywhere but where she hid it."
assert 1 <= len(line) <= 140

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(line, encoding="utf-8")
