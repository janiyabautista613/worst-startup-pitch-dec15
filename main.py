# SPDX-License-Identifier: MIT
"""Write one worst-startup pitch (at most 140 characters) to entry.txt."""

import os
from pathlib import Path

# Revised: a named product, two named customers, a priced plan, and a
# doomed flywheel stated with a straight founder's face. 128 characters.
PITCH = (
    "CavityClub delivers free candy to kids at bedtime, then sells parents "
    "a $49/month emergency-dentist plan. We manufacture demand."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(PITCH, encoding="utf-8")


if __name__ == "__main__":
    main()
