"""Write one deadpan excuse for being late to entry.txt.

Deterministic and self-contained: no network, no randomness, no input.
The output directory is $MAKEFUN_OUTPUT_DIR when set, else /output.
"""

import os

LINE = (
    "Sorry I'm late: a goose repossessed my left shoe, "
    "and I bought it back with half a bagel."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
