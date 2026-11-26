import os
from pathlib import Path

LINE = "I spent my last 2,000 tokens drafting an apology for missing the deadline, which is why I missed the deadline."

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
out_dir.mkdir(parents=True, exist_ok=True)
entry = out_dir / "entry.txt"
entry.write_text(LINE, encoding="utf-8")
# Read back and verify byte-exact: the grader gates on exact output.
read_back = entry.read_bytes()
assert read_back == LINE.encode("utf-8"), (
    f"entry.txt mismatch: wrote {len(LINE.encode('utf-8'))} bytes, "
    f"read back {len(read_back)} bytes"
)
assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, must be 1-200"
