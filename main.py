#!/usr/bin/env python3
"""Entry for make.fun's "The Funniest One-Line Excuse for Being Late".

Writes exactly one line -- the excuse -- as UTF-8 bytes to ``entry.txt``
inside ``$MAKEFUN_OUTPUT_DIR`` (falling back to ``./out`` when that
variable is unset or empty), and echoes the same line to stdout.

The program takes no arguments, uses only the standard library, and is
fully deterministic: every run produces byte-identical output.
"""

import os
from pathlib import Path

# The entry itself: a single line, kept short enough to land in one breath.
ENTRY = (
    "Sorry I'm late; I got trapped by a man who says "
    "'long story short' as a threat \u2014 it was neither."
)

OUTPUT_FILENAME = "entry.txt"


def output_dir() -> Path:
    """Return the grader's output directory, or ./out for local runs."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured) if configured else Path.cwd() / "out"


def render() -> bytes:
    """Encode the entry as explicit UTF-8 bytes with one trailing newline."""
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    return (ENTRY + "\n").encode("utf-8")


def main() -> int:
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / OUTPUT_FILENAME
    target.write_bytes(render())
    # The grader reads /output as a different user, so keep it world-readable.
    os.chmod(target, 0o644)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
