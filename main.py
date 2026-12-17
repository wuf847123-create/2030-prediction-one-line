"""One funny, realistic prediction about ordinary life in 2030.

Grandma's kitchen can message the family when the soup is ready,
but Grandma still gets to pretend the idea was never hers.
"""

import os
from pathlib import Path

LINE = (
    "By 2030, Grandma's kitchen will text us when the soup is ready, "
    "and Grandma will pretend she never asked it to."
)


def main() -> None:
    assert "\n" not in LINE
    assert LINE == LINE.strip()
    assert len(LINE) == 111
    assert 1 <= len(LINE) <= 160
    print(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
