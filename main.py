"""One-line sick-day excuse entry.

Writes a single excuse (at most 160 characters) to entry.txt inside the
output directory the grader provides.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry, I can't come in: I sneezed so hard my soul left my body, "
    "saw today's meeting invite, and is refusing to re-enter until tomorrow."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 160, len(EXCUSE)
    assert "\n" not in EXCUSE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
