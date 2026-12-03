"""Drama Queen Houseplant — make.fun entry.

Writes one dramatic, funny line in the voice of a neglected houseplant
to <output>/entry.txt. The line is the tournament winner from
candidates.md (#19, 139 chars): a first-person complaint from a plant
nobody has watered, with the neglect clear, the stakes raised through
betrayal and wounded dignity, and the punch in the final clause.

Stdlib only. The output directory is resolved from MAKEFUN_OUTPUT_DIR,
falling back to /output, then ./out next to this file. Sources are
resolved from this file's own directory, never from process.cwd().
"""

import os
import sys

LINE = (
    "You told your date I was 'thriving.' I am a skeleton in a $40 pot, "
    "holding my last leaf like a white flag at a surrender I never agreed to."
)


def output_dir() -> str:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output"):
        return "/output"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "out")


def check_gate(line: str) -> None:
    """Enforce the sealed gate ourselves: UTF-8 text, 1-140 chars,
    not only whitespace. Fail loudly rather than emit an invalid entry."""
    line.encode("utf-8")  # raises if not valid UTF-8
    if not (1 <= len(line) <= 140):
        raise ValueError(f"entry is {len(line)} chars, gate needs 1-140")
    if not line.strip():
        raise ValueError("entry is only whitespace")


def main() -> int:
    check_gate(LINE)
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {path} ({len(LINE)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
