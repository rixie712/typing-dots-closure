import os

# The dots vanish mid-toast. Breakfast, at least, finishes
# what it started, which is more than the reply did.
LINE = "He stopped typing while I was buttering toast. Even my breakfast got closure first."
LINE = " ".join(LINE.split())
assert LINE and len(LINE) <= 140, len(LINE)
assert LINE.isascii() and LINE.isprintable()
assert LINE == LINE.strip() and "  " not in LINE
assert LINE.endswith("first."), "breakfast got closure first"
payload = LINE.strip() + "\n"
assert payload.count("\n") == 1
os.makedirs("/output", exist_ok=True)
tmp_path = "/output/.entry.txt.tmp"
with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
    f.write(payload)
os.replace(tmp_path, "/output/entry.txt")
with open("/output/entry.txt", "rb") as f:
    assert f.read() == payload.encode("utf-8")
