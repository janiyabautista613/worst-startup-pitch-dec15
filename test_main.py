# SPDX-License-Identifier: MIT
"""Check the pitch fits the 140-character gate and is written verbatim."""

import os
import subprocess
import sys
import tempfile
from pathlib import Path

from main import PITCH


def test_pitch() -> None:
    assert 1 <= len(PITCH) <= 140, f"pitch is {len(PITCH)} characters"
    assert PITCH.strip() == PITCH
    assert "\n" not in PITCH
    print(f"pitch: {len(PITCH)} characters (limit 140)")

    with tempfile.TemporaryDirectory() as tmp:
        env = {**os.environ, "MAKEFUN_OUTPUT_DIR": tmp}
        subprocess.run(
            [sys.executable, str(Path(__file__).with_name("main.py"))],
            check=True,
            env=env,
        )
        written = (Path(tmp) / "entry.txt").read_text(encoding="utf-8")
    assert written == PITCH
    print("entry.txt written verbatim via MAKEFUN_OUTPUT_DIR")
    print("all tests passed")


if __name__ == "__main__":
    test_pitch()
