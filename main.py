#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

Writes one excuse for arriving late -- a single sentence under
140 characters -- to /output/entry.txt and prints it.

The line follows the winner pattern: one concrete scene (the 7:40
bus), one named third person (Dave, the driver), an escalation
(sprinting, waved, doors shut) and a twist in the final clause.
"""

import os
from pathlib import Path

EXCUSE = (
    "My 7:40 bus driver Dave saw me sprinting, waved, "
    "and shut the doors like we'd broken up in 2019."
)


def output_dir() -> Path:
    """Resolve the output directory from the environment, never cwd."""
    here = Path(__file__).resolve().parent
    env = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR")
    if env:
        return Path(env)
    return Path("/output")


def main() -> None:
    line = EXCUSE.strip()
    assert 1 <= len(line) <= 140, "excuse must be 1-140 characters"
    assert line.count("\n") == 0, "excuse must be a single line"
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    os.chmod(target, 0o644)
    print(line)


if __name__ == "__main__":
    main()
