"""One-line Indonesia entry for make.fun.

Writes the line to entry.txt in the output directory.
The line is well inside the 280-character gate.
"""

import os

ENTRY = "Watch sunrise spill over a smoking volcano, eat rendang that ruins all other beef forever, then wade into water so clear you can count your toes — Indonesia isn't a holiday, it's the reason you finally book the flight."
LIMIT = 280


def run() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, must be 1-{LIMIT}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    run()
