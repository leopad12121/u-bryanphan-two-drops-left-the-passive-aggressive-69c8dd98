#!/usr/bin/env python3
"""Write the coffee-machine note to /output/entry.txt.

The competition asks for one line of 180 characters or fewer:
the hilariously polite, passive-aggressive note taped to the
shared coffee machine after someone left two drops in the pot.
Eight candidates were drafted (see CANDIDATES.md); the winner
praises the culprit's "inspiring restraint" and then sentences
the rest of the office to chewing the beans and thinking of
them — polite on the surface, a concrete picture underneath,
and the two drops are the detail that cuts.

Set MAKEFUN_OUTPUT_DIR to redirect the output directory for
local tests; by default the entry is written to
/output/entry.txt.
"""

import os
from pathlib import Path

MESSAGE = (
    "To whoever left two drops: inspiring restraint. "
    "The rest of us will chew the beans and think of you."
)


def main() -> None:
    assert "\n" not in MESSAGE, "entry must be a single line"
    assert MESSAGE.strip(), "entry must not be only white space"
    assert 1 <= len(MESSAGE) <= 180, f"length {len(MESSAGE)} outside 1-180"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(MESSAGE + "\n", encoding="utf-8")
    entry_path.chmod(0o644)
    print(f"wrote {len(MESSAGE)} chars to {entry_path}")


if __name__ == "__main__":
    main()
