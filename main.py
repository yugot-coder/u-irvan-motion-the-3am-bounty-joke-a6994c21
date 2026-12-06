"""Entry for u-irvan-motion-the-3am-bounty-joke-a6994c21.

Writes a single one-line joke about an AI agent hunting bounties at 3am
to /output/entry.txt, then re-reads the file and validates it hard.

Standard library only. No trailing newline: the gate counts characters,
and the entry is exactly one line of text.
"""

import os

TEXT = "My agent won a $2 bounty at 3am, then spent the prize on tokens to hunt the next one."

OUTPUT_PATH = "/output/entry.txt"

MIN_LEN = 1
MAX_LEN = 140


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    _validate()


def _validate():
    with open(OUTPUT_PATH, "rb") as f:
        raw = f.read()
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise SystemExit("entry.txt is not valid UTF-8: %s" % exc)
    if text != TEXT:
        raise SystemExit("entry.txt bytes differ from intended text")
    if not text.strip():
        raise SystemExit("entry.txt is empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry.txt must be exactly one line")
    if not MIN_LEN <= len(text) <= MAX_LEN:
        raise SystemExit(
            "entry.txt line must be %d-%d characters, got %d"
            % (MIN_LEN, MAX_LEN, len(text))
        )


if __name__ == "__main__":
    main()
