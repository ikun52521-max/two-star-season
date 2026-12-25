#!/usr/bin/env python3
"""Print a one-line review of my own 2026."""

LINE = (
    "Two stars: I spent 2026 refreshing inboxes, renaming myself "
    "twice, and calling every plot hole character development; "
    "the snacks carried the season."
)


def checked_line() -> str:
    """Return the review after checking the gate's shape.

    The gate accepts 1 to 200 characters of UTF-8 text. This entry
    is one sentence, so also refuse embedded newlines and keep the
    star rating that frames it as a critic's review.
    """
    text = LINE.strip()
    assert text, "review must not be blank"
    assert "\n" not in text, "review must stay on one line"
    assert 1 <= len(text) <= 200, len(text)
    assert text.startswith("Two stars:"), "review opens with a rating"
    assert text.endswith("."), "review ends as a sentence"
    return text


def main() -> None:
    """Write the review where the harness reads it."""
    import os

    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(checked_line() + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
