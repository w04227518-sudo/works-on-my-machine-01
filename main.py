from pathlib import Path

line = (
    "It works on my machine because in March I quietly set "
    "UNDOCUMENTED_FLAG=please and told no one; production discovered "
    "this at 9:03, live, with the CEO watching."
)

output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(line, encoding="utf-8")
