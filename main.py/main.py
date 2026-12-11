"""Your Session Has Expired: The One-Line Version That Hurts.

Writes exactly one line (105 characters) to /output/entry.txt:
the "your session has expired, please log in again" notice,
rewritten as funny and as painful as possible.
Standard library only; deterministic; no network, no input files.
"""

import os

# The line: the system forgets your work but remembers you for the ads.
# Punchline lands on the final words ("your shoe size"); nothing here
# restates the notice or explains the joke.
# Verified length: 105 characters (gate allows 1-199), one line, ASCII.
LINE = (
    "Your session has expired. Please log in again. Your essay is gone, "
    "but the ads still know your shoe size."
)

MIN_CHARS = 1
MAX_CHARS = 199


def main() -> None:
    line = LINE
    assert MIN_CHARS <= len(line) <= MAX_CHARS, len(line)
    assert line.strip(), "line must not be only whitespace"
    assert "\n" not in line, "exactly one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
