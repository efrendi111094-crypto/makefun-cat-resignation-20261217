"""The Cat's One-Line Resignation Letter.

Gate (from RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 200
characters, not only white space. The judge additionally wants one line of
at most 25 words: a formal resignation letter in which a house cat quits
its job of living with its human, deadpan and played straight.
"""

import os
import sys

MAX_CHARS = 200
MAX_WORDS = 25


def build_letter() -> str:
    """Assemble the resignation: formal opening, the incident, the sting."""
    opening = "I hereby resign after 6 years:"
    incident = "on Tuesday my 5:47 a.m. bowl was only half full,"
    sting = "and I did not yowl daily for this disrespect."
    return " ".join([opening, incident, sting])


def validate(line: str) -> None:
    """Refuse to ship anything the gate or the judge's brief would reject."""
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, gate allows 1-{MAX_CHARS}")
    words = line.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry is {len(words)} words, brief allows {MAX_WORDS}")
    if "resign" not in line:
        raise ValueError("the cat must actually resign")


def main() -> int:
    line = build_letter()
    validate(line)
    payload = line.encode("utf-8")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as handle:
        handle.write(payload)

    with open(out_path, "rb") as handle:
        written = handle.read()
    if written != payload:
        raise RuntimeError("read-back mismatch: entry.txt is not byte-for-byte")
    written.decode("utf-8")  # gate requires UTF-8 text

    print(line)
    print(f"chars={len(line)} words={len(line.split())} bytes={len(payload)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
