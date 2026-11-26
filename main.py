"""Funniest Time Machine Warning Label entry.

Writes one line -- the funniest time machine warning label -- to
entry.txt in the output directory. Stdlib only, no network, no
secrets, fully deterministic: the same line every run.
"""

import os

WARNING_LINE = (
    "WARNING: Do not meet yourself. The warranty covers one (1) "
    "timeline and you are already using two."
)


def checked(line: str) -> str:
    """Return the line if it is a valid single-line entry, else fail."""
    text = line.strip()
    if not text or "\n" in text or len(text) > 120:
        raise SystemExit("entry line must be one line of 1-120 characters")
    return text


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    line = checked(WARNING_LINE)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
