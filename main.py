#!/usr/bin/env python3
"""Write the forgetting-to-reply excuse (gate: <=200 chars, one sentence)."""
import os
from pathlib import Path

LINE = (
    "I replied to you so brilliantly in my head that my phone, jealous, "
    "refused to type it - then three days passed and even I believed "
    "I had sent it."
)

def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    if Path("/output").is_dir() and os.access("/output", os.W_OK):
        return Path("/output")
    return Path("./output")

def validate(line: str) -> str:
    assert "\n" not in line and 1 <= len(line) <= 200 and line.strip()
    return line

def main() -> None:
    validate(LINE)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)

if __name__ == "__main__":
    main()
