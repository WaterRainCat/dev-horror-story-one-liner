#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story.

Writes a single line -- one horror story for developers, told in
exactly one sentence of no more than 200 characters -- to
<output dir>/entry.txt. The output directory comes from the
MAKEFUN_OUTPUT_DIR environment variable and defaults to /output.

Python 3.13 standard library only, no network access.
"""

import os
import sys

LINE = (
    "I deployed on Friday at 5pm, and the only backup of the production "
    "database was on the laptop I had just wiped."
)

MAX_CHARS = 200


def _check_format(line: str) -> None:
    """Format gates: non-blank, single line, 1-200 characters, UTF-8."""
    if not line or not line.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    try:
        line.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError(f"entry must be UTF-8 text: {exc}") from exc
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    if len(line.split()) < 10:
        raise ValueError(
            "entry is too short to hold a horror story "
            f"({len(line.split())} words)"
        )
    if not all(ord(ch) < 128 for ch in line):
        raise ValueError("entry must be plain ASCII English")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")


def _check_single_sentence(line: str) -> None:
    """Single-sentence gate: exactly one period, the terminal one."""
    if not line.endswith(".") or line.endswith(".."):
        raise ValueError("entry must end with a single terminal period")
    if line.count(".") != 1:
        raise ValueError("entry must contain exactly one period")
    body = line[:-1]  # strip the terminal period
    if ". " in body or "!" in line or "?" in line:
        raise ValueError("entry must be a single sentence")


def _check_horror(line: str) -> None:
    """Story gates: family friendly, and a real dev nightmare — a Friday
    deploy whose only backup was destroyed by the narrator's own hand."""
    banned = {"damn", "hell", "shit", "fuck", "bitch", "crap"}
    words = {w.strip(".,'\"").lower() for w in line.split()}
    if words & banned:
        raise ValueError("entry must be family friendly")
    lowered = line.lower()
    if "friday" not in lowered or "backup" not in lowered:
        raise ValueError(
            "entry must name the nightmare (a Friday deploy, its backup)"
        )
    if "wiped" not in lowered:
        raise ValueError(
            "entry must land the self-inflicted payoff (the backup wiped)"
        )


def validate(line: str) -> None:
    """Check the entry line against the competition rules.

    Format gates: non-blank, single line, 1-200 characters (the gate),
    UTF-8 encodable. Story gates: the line must be a single sentence --
    one terminal period, no sentence break (". ") inside, no other
    sentence terminator -- written in plain English and family friendly
    (no profanity), and must name a real dev nightmare: a Friday deploy
    whose only backup was wiped by the narrator.
    """
    _check_format(line)
    _check_single_sentence(line)
    _check_horror(line)


def main() -> int:
    try:
        validate(LINE)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # Write atomically (temp file in the same directory, then rename) so a
    # crash can never leave a half-written entry behind, then read the file
    # back and re-validate what actually landed on disk.
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.replace(tmp_path, path)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != LINE + "\n":
        print("error: entry.txt on disk does not match the validated line",
              file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
