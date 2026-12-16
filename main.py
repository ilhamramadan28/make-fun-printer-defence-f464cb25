import os

LINE = (
    "In my defence, it was called final_final_v9, it arrived five "
    "minutes before the deadline, and I am a printer, not a priest. "
    "I did not jam; I fainted."
)

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
path = os.path.join(out, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(LINE)
os.chmod(path, 0o644)
