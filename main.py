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


def validate(text: str) -> str:
    """Return text unchanged when it fits the one-line gate."""
    if not 1 <= len(text) <= 160:
        raise ValueError(f"excuse is {len(text)} characters, limit is 160")
    if "\n" in text or not text.strip():
        raise ValueError("excuse must be one non-blank line")
    return text


def main() -> None:
    excuse = validate(EXCUSE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(excuse, encoding="utf-8")


if __name__ == "__main__":
    main()
