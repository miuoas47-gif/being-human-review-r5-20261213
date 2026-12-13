#!/usr/bin/env python3
"""Print and save a one-line product review of being human."""

import os

REVIEW = (
    "My ancestors outran saber-toothed tigers so I could fumble for a card "
    "while a cashier's smile expires, 2/5 stars."
)


def main() -> None:
    output_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(REVIEW + "\n")
    os.chmod(path, 0o644)
    print(REVIEW)


if __name__ == "__main__":
    main()
