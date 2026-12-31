"""The bus explains itself, in one sentence.

Writes exactly one sentence to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR when set, else /output), and prints it.
"""

import os

LINE = (
    "I saw you waving, I swear, but the lady in the third row had just "
    "pulled my cord and dispatch was already yelling about my schedule."
)


def main() -> None:
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
