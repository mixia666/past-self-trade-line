"""Write one line to your past self before that trade, to /output/entry.txt.

Deterministic: the same line, byte for byte, on every run. No network,
no extra files, no randomness.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_FILE = "entry.txt"
MAX_CHARS = 280

WARNING = "Hey, past me: the coin your barber tipped you on is about to drop 80% "
ACTION = "-- sell now, keep the rent, "
LESSON = "and never take financial advice from a man holding clippers."

LINE_PARTS = (WARNING, ACTION, LESSON)


def build_line():
    """Join the warning, the action and the lesson, ending with a newline."""
    return "".join(LINE_PARTS) + "\n"


def validate_line(text):
    """The gate needs UTF-8 text of 1 to 280 characters, not only whitespace."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("line must be 1 to %d characters, got %d" % (MAX_CHARS, len(text)))
    if not text.strip():
        raise ValueError("line must not be only whitespace")
    text.encode("utf-8")


def output_path():
    return os.path.join(OUTPUT_DIR, OUTPUT_FILE)


def write_entry(text):
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # The grader reads /output as another user: the file must be world-readable.
    os.chmod(path, 0o644)


def main():
    line = build_line()
    validate_line(line)
    write_entry(line)


if __name__ == "__main__":
    main()
