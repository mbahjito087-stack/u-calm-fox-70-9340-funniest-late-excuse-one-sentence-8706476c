#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged — one-line entry.

The excuse: a goose stole my car keys, and by the time I negotiated
their return, it had unionized the whole parking lot. Absurd cause,
concrete detail, twist at the end — one tight spoken sentence.

The program writes that single sentence to /output/entry.txt, exactly
as the gate expects: UTF-8 text, 1 to 199 characters, one sentence,
no trailing newline, so the file is byte for byte the sentence itself.
"""

import argparse
import os
import sys

LINE = "A goose stole my car keys, and by the time I negotiated their return, it had unionized the whole parking lot."

DEFAULT_OUTPUT = "/output/entry.txt"

MIN_CHARS = 1
MAX_CHARS = 199


def validate(text):
    """The gate only accepts 1-199 characters of real text, one sentence."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "line must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if not text.strip():
        raise ValueError("line must not be only white space")
    if text != text.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    if "  " in text:
        raise ValueError("line must not contain double spaces")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("line must be exactly one sentence")
    text.encode("utf-8")


def write_entry(text, path):
    """Write the sentence byte for byte, no trailing newline added."""
    validate(text)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    # Read back and prove the file is byte for byte the sentence itself:
    # no trailing newline, no encoding surprise, deterministic every run.
    with open(path, "rb") as handle:
        written = handle.read()
    if written != text.encode("utf-8"):
        raise ValueError("entry file does not match the line byte for byte")


def main(argv):
    parser = argparse.ArgumentParser(
        description="Write the late excuse to entry.txt."
    )
    parser.add_argument(
        "path",
        nargs="?",
        default=DEFAULT_OUTPUT,
        help="where to write the line (default: %(default)s)",
    )
    args = parser.parse_args(argv[1:])
    write_entry(LINE, args.path)
    sys.stdout.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
