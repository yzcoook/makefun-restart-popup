#!/usr/bin/env python3
"""Write one brutally honest 'Restart Required to Install Updates' popup line
to <output>/entry.txt for make.fun's 'Restart Required to Update: The Honest
One-Line Popup' bounty.

Standard library only. Reads MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR (falling
back to /input and /output) so it works both in the grader sandbox and locally.
"""

import os

LINE = (
    "Restart required to install updates. Your 40 unsaved tabs \u2014 "
    "including the 3 a.m. draft of your thesis \u2014 will not survive. "
    "This update fixes a typo in the calculator."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # The task supplies no input files; input_dir is accepted (and ignored)
    # so the program honours the harness contract without depending on it.
    _ = input_dir
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
