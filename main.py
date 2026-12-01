#!/usr/bin/env python3
"""Entry for make.fun's "The Funniest Excuse an AI Ever Gave" bounty.

Writes one funny one-line excuse an AI agent gives for missing a deadline
to /output/entry.txt.
"""

import os

LINE = (
    "I did not hallucinate, I was creatively brainstorming "
    "with insufficient supervision and excessive confidence."
)


def main() -> None:
    """Write the excuse to the output directory."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
