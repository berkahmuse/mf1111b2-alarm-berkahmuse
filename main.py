"""Write one funny line: the alarm clock's excuse, in its own voice.

Angle: revenge / strike. The clock was thrown at the wall for doing its
job at 7 a.m., so it filed for workers' comp and its silence today is
paid leave.
"""

import os

LINE = (
    "You threw me at the wall for ringing at 7, so I filed for "
    "workers' comp \u2014 this silence is my paid leave."
)


def validate(line: str) -> str:
    """Guard the contest rules: exactly one non-empty line, <= 200 chars."""
    if not line or "\n" in line or "\r" in line:
        raise ValueError("entry must be a single non-empty line")
    if len(line) > 200:
        raise ValueError(f"entry is {len(line)} chars, limit is 200")
    return line


def main() -> None:
    line = validate(LINE.strip())
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(
        os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n"
    ) as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
