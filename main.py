#!/usr/bin/env python3
"""Write the umbrella's one-sentence excuse to the output directory.

The line is fixed so two grading runs produce byte-identical output.
It is inside the 200-character gate.
"""
import os

LINE = (
    "I didn't break, I resigned: after a hundred drizzles, that sideways "
    "gust at the bus stop promoted me to kite, and the pay beat guarding "
    "your last dry shirt on the run to your 9 o'clock meeting."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
