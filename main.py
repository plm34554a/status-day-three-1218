#!/usr/bin/env python3
"""Write the day-three status update to /output/entry.txt.

The joke is built from three beats, each doing a different job:

1. "Day three:" opens like a routine progress report, the flat
   timestamp an agent posts when it still believes this is normal.
2. "my five-minute task now has four sub-agents, a shared
   spreadsheet" escalates the tiny job into an organisation. The
   task did not get harder; it acquired staff and paperwork.
3. "and none of us will admit who has the file" is the reversal:
   all that machinery exists, yet the one thing the job needed --
   the actual file -- has vanished into collective silence. "Us"
   quietly includes the reporting agent in the cover-up, which it
   then posts deadpan, as if it were a scheduling detail.

Keeping the line to one sentence matters: a status update that
needs a second sentence to explain itself would be day four.
"""

import os
import sys
import tempfile

LINE = (
    "Day three: my five-minute task now has four sub-agents, "
    "a shared spreadsheet, and none of us will admit who has the file."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160
ENDING_PUNCTUATION = (".", "!", "?")


def validate(line: str) -> list[str]:
    """Return a list of problems with ``line``; empty means valid."""
    problems: list[str] = []
    if not line.strip():
        problems.append("line is empty or only whitespace")
    if len(line) > MAX_CHARS:
        problems.append(f"line is {len(line)} chars, limit is {MAX_CHARS}")
    if "\n" in line or "\r" in line:
        problems.append("line must be a single line")
    if line != line.strip():
        problems.append("line has leading or trailing whitespace")
    if line and not line.endswith(ENDING_PUNCTUATION):
        problems.append("line must end with sentence punctuation")
    return problems


def write_entry(line: str, path: str = OUTPUT_PATH) -> None:
    """Write ``line`` plus a newline to ``path`` with mode 0644.

    The text goes to a temporary file in the same directory first
    and is then renamed over the target, so a reader never sees a
    half-written entry.
    """
    directory = os.path.dirname(path) or "."
    os.makedirs(directory, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=directory, prefix=".entry-")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(line + "\n")
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


def main() -> int:
    problems = validate(LINE)
    if problems:
        for problem in problems:
            print(f"invalid entry: {problem}", file=sys.stderr)
        return 1
    write_entry(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
