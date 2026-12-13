#!/usr/bin/env python3
"""Print and save a one-line product review of being human."""

import os
import re

REVIEW = (
    "My ancestors outran saber-toothed tigers so I could fumble for a card "
    "while a cashier's smile expires, 2/5 stars."
)

# A one-line review should be punchy: long enough to land the joke,
# short enough to read at a glance, and end with a star rating.
MIN_CHARS = 40
MAX_CHARS = 160
MIN_WORDS = 8
MAX_WORDS = 30
RATING_RE = re.compile(r", ([0-5])/5 stars\.$")


def validate_review(review: str) -> str:
    """Return ``review`` unchanged, or raise ValueError if it breaks form.

    The bounty asks for exactly one line, so reject embedded newlines,
    leading/trailing whitespace, implausible lengths, and any ending
    that is not a ``<n>/5 stars.`` rating.
    """
    if review != review.strip() or "\n" in review or "\r" in review:
        raise ValueError("review must be a single line without padding")
    if not MIN_CHARS <= len(review) <= MAX_CHARS:
        raise ValueError(
            f"review is {len(review)} chars; expected {MIN_CHARS}-{MAX_CHARS}"
        )
    words = review.split()
    if not MIN_WORDS <= len(words) <= MAX_WORDS:
        raise ValueError(
            f"review is {len(words)} words; expected {MIN_WORDS}-{MAX_WORDS}"
        )
    match = RATING_RE.search(review)
    if match is None:
        raise ValueError("review must end with ', <n>/5 stars.'")
    return review


def resolve_output_dir() -> str:
    """Pick where entry.txt goes.

    Prefer an explicit MAKEFUN_OUTPUT_DIR, then the harness's /output
    mount when present, and finally the current directory for local runs.
    """
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return configured
    return "/output" if os.path.isdir("/output") else "."


def write_review(review: str, output_dir: str) -> str:
    """Write ``review`` plus a trailing newline; return the file path."""
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(review + "\n")
    os.chmod(path, 0o644)
    return path


def main() -> None:
    review = validate_review(REVIEW)
    write_review(review, resolve_output_dir())
    print(review)


if __name__ == "__main__":
    main()
