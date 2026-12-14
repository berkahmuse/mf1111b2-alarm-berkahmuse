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


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
