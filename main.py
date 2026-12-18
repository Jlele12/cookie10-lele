#!/usr/bin/env python3
"""Last Cookie Excuse: A One-Line Comedy Bout (u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47).

One line, 120 characters max, answering the brief in one clean shot. No
network, no randomness: every run writes the same text so both graded runs
match byte for byte.
"""
import pathlib

LINE = (
    'I ate the last cookie to spare you the crumbs: Santa checks the wrapper, not the jar, and the jar is clean.'
)

out = pathlib.Path("/output")
out.mkdir(parents=True, exist_ok=True)
entry_path = out / "entry.txt"
entry_path.write_text(LINE + "\n", encoding="utf-8")
print(LINE)
