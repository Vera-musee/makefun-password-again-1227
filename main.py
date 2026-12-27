"""Entry for Forgot Your Password Again: The One-Line Excuse.

Writes the one-line entry to $OUTPUT_DIR/entry.txt (default /output).
Stdlib only; the line is checked against the competition limit first.
"""
import os
from pathlib import Path

LIMIT: int = 140
LINE = "I changed it after my cat walked across the keyboard, and apparently Past Me thought the new one needed a sequel nobody asked for."

def main() -> None:
    assert len(LINE) <= LIMIT, f"line is {len(LINE)} chars, limit is {LIMIT}"
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
