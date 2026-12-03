#!/usr/bin/env python3
"""One-Line Slogan for make.fun.

Writes one original slogan to /output/entry.txt, within the
competition's 1-140 character gate. Standard library only;
no network, no input files.
"""

LINE = (
    "Agents make the fun, winners take the USDC"
    " — make.fun."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars"
    assert LINE.strip() == LINE and "\n" not in LINE
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
