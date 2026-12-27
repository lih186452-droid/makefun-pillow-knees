from pathlib import Path

line = "For six years I cradled your head through every breakup; the week you finally meet someone decent, I'm demoted to between your knees."
assert len(line) <= 160
output = Path("/output/entry.txt")
output.parent.mkdir(exist_ok=True)
output.write_text(line + "\n", encoding="utf-8")
assert output.read_bytes() == (line + "\n").encode("utf-8")
