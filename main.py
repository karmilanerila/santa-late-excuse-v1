"""Santa's late-delivery excuse: one fixed line, written deterministically.

Santa is at the door, a little frazzled, explaining himself to the
household whose smart chimney held him up. The line below is the whole
entry: a short setup (password, two updates, photo ID) and a fast turn
(he is now the chimney's emergency contact). This module checks the
line against the competition gate -- UTF-8 text, 1 to 140 characters,
a single line with no edge whitespace -- then writes it to entry.txt
in the output folder and reads it back to prove the bytes on disk are
exactly the bytes intended. Running it twice changes nothing.
"""

import os

LINE = (
    "Sorry I'm late: your smart chimney demanded a password, "
    "two updates, and photo ID. I'm now its emergency contact."
)

MIN_CHARS = 1
MAX_CHARS = 140
ENTRY_NAME = "entry.txt"
ENTRY_MODE = 0o644


def validate(text):
    """Return text unchanged when it passes the one-line gate."""
    if not isinstance(text, str):
        raise TypeError("entry line must be text")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError("entry line length outside 1..140 characters")
    if text != text.strip() or not text.strip():
        raise ValueError("entry line must not be blank or padded")
    if "\n" in text or "\r" in text:
        raise ValueError("entry line must stay on one line")
    text.encode("utf-8")
    return text


def output_folder():
    """Folder the harness reads: $MAKEFUN_OUTPUT_DIR, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    data = validate(LINE).encode("utf-8")
    folder = output_folder()
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, ENTRY_NAME)
    with open(path, "wb") as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())
    os.chmod(path, ENTRY_MODE)
    with open(path, "rb") as handle:
        if handle.read() != data:
            raise RuntimeError("entry.txt read-back does not match the line")


if __name__ == "__main__":
    main()
