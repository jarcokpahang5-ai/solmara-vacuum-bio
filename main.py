"""Solmara Vacuum Bio: the funniest robot-vacuum dating bio, one line.

Writes the bio to ``<MAKEFUN_OUTPUT_DIR>/entry.txt`` (default
``/output``). Pure Python standard library, deterministic, no network.
"""

import os

# The bio: a robot vacuum writing about itself on a dating app,
# in the machine's own voice.
BIO = (
    "Swipe right: I suck (literally). "
    "I map your whole flat on date one and always return to my dock. "
    "Low maintenance, high suction, zero drama - just dust."
)


MAX_CHARS = 160


def main() -> None:
    # Guard the gate: one line, 1 to 160 characters, UTF-8.
    if not (1 <= len(BIO) <= MAX_CHARS):
        raise ValueError(f"bio is {len(BIO)} characters, must be 1-{MAX_CHARS}")
    if "\n" in BIO or "\r" in BIO:
        raise ValueError("bio must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(BIO)


if __name__ == "__main__":
    main()
