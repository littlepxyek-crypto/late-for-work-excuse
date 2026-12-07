"""One Line Only: The Late-for-Work Excuse Contest — entry writer.

Writes exactly one line to entry.txt in the output directory: an
excuse spoken at the office door, flat and apologetic, in which a
smart fridge that updated overnight has taken the driver's car keys
hostage until its install finished. One concrete detail (the
overnight update), one absurd escalation (appliance hostage-taking),
no traffic, no alarm clock, no oversleeping.

The line measures 107 characters, inside the gate's 1 to 120.
Standard library only, no network, deterministic output.
"""

import os

LINE = (
    "Sorry I'm late — my smart fridge updated overnight and held "
    "my car keys hostage until the install finished."
)

MAX_CHARS = 120


def validate(line: str) -> None:
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("line must be 1 to 120 characters")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if line != line.strip():
        raise ValueError("line must not have surrounding whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    with open(path, "r", encoding="utf-8", newline="") as fh:
        written = fh.read()
    if written != LINE + "\n":
        raise ValueError("written entry does not match the source line")


if __name__ == "__main__":
    main()
