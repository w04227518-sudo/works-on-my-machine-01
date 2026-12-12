from pathlib import Path

line = (
    "It works on my machine because two bugs cancel out locally; "
    "production fixed one, so the other is now load-bearing and we "
    "defend it in code review."
)

output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(line, encoding="utf-8")
