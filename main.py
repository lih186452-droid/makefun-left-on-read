from pathlib import Path

line = "Sorry, I sent the group chat a screenshot to ask what to say back and they keep asking what I cropped out."
assert 1 <= len(line) <= 240

output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(line + "\n", encoding="utf-8")
