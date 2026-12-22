"""One-line excuse for wearing pajamas all day.

The excuse stacks three small domestic disasters (cat on the jeans,
dryer-shrunk shirt, boss's own words) and lands on the twist: the
"whole self" that showed up is the 7 a.m. one, still in pajamas.
"""

import os
from pathlib import Path

LINE = (
    "The cat slept on my jeans, the dryer shrank my shirt, and my boss "
    "said 'bring your whole self to work,' so I brought the 7 a.m. self."
)

MAX_CHARS = 200


def validate(line: str) -> str:
    if "\n" in line or not line.strip():
        raise ValueError("entry must be one non-empty line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, gate allows at most {MAX_CHARS}")
    if "pajama" in line.lower():
        raise ValueError("the excuse should show the pajamas, not name them")
    return line


def main() -> None:
    line = validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    print(line)
    print(f"wrote {target} ({len(line)} chars, {len((line + chr(10)).encode())} bytes)")


if __name__ == "__main__":
    main()
