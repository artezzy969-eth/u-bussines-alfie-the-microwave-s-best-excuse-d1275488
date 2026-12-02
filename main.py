"""The Microwave's Best Excuse.

Writes the microwave's one-line excuse to <MAKEFUN_OUTPUT_DIR>/entry.txt
(or /output/entry.txt when the variable is unset).
Standard library only; no network, no randomness, no wall-clock.
Deterministic: every run produces byte-identical output.
"""

import os
from pathlib import Path

LINE = "Your soup's still cold, but my beep showed up on time — at least one of us keeps a promise."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
