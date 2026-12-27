from pathlib import Path

expected = "For six years I cradled your head through every breakup; the week you finally meet someone decent, I'm demoted to between your knees."
assert expected in Path(__file__).with_name("main.py").read_text(encoding="utf-8")
assert len(expected) <= 160
print("OK")
