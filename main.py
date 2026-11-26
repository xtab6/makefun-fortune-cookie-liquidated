"""Fortune Cookie for the Liquidated Trader — make.fun entry.

Writes one fortune-cookie line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when set), deterministically:
the same bytes on every run. No network, no randomness, no clock.

The fortune (15 words, 91 chars, one line):
  "You will meet a tall, dark stranger: your liquidation price,
  waiting patiently at the door."
The classic fortune-cookie opening ("you will meet a tall, dark
stranger") turns on the trader: the stranger is his own liquidation
price, waiting at the door. Oracular phrasing, rueful punchline.
"""

import os
import shutil

FORTUNE = (
    "You will meet a tall, dark stranger: "
    "your liquidation price, waiting patiently at the door."
)

MAX_CHARS = 160
MAX_WORDS = 20


def main():
    words = FORTUNE.split()
    assert 1 <= len(words) <= MAX_WORDS, "fortune must be 1-20 words"
    assert 1 <= len(FORTUNE) <= MAX_CHARS, "fortune must be 1-160 chars"
    assert "\n" not in FORTUNE, "fortune must be a single line"
    assert FORTUNE.strip() == FORTUNE, "fortune must not be only whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clean only the contents of the output folder, never the folder itself.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.unlink(path)

    with open(
        os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline=""
    ) as f:
        f.write(FORTUNE)
    print(FORTUNE)


if __name__ == "__main__":
    main()
