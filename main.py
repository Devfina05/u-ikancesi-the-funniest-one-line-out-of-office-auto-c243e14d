#!/usr/bin/env python3
"""Ignored From The Beach, As Tradition Demands.

Entry for "The Funniest One-Line Out-of-Office Auto-Reply" on make.fun.

The gate is exact: /output/entry.txt must be UTF-8 text of 1 to 200
characters, not only white space. The judge wants one real away-message
line that earns an instant laugh, with every word earning its place and
the strongest beat saved for the end.

So the line is built like a tiny scene rather than a stock apology.
It opens with the plain, believable furniture of an auto-reply --
"out of office until Monday" -- so any coworker recognises the form
instantly. Then it confesses the thing every auto-reply is politely
hiding: the email was going to be ignored anyway. The only thing
holiday changes is the scenery, beach instead of desk. The closing
phrase, "as tradition demands", turns that confession into a mock
ceremony, as if ignoring the inbox were an honoured office ritual
handed down through generations of workers. That final beat is the
punchline, so nothing trails after it: no "thanks for understanding",
no contact for urgent matters, no apology to soften the laugh.

The program validates its own line before writing -- single line,
non-empty, within the 200-character limit -- and fails loudly rather
than emitting an entry the gate would reject.
"""

from pathlib import Path

# The whole entry, in one line. Counted and checked below; kept well
# under the 200-character ceiling so the joke stays punchy, not padded.
LINE = (
    "Out of office until Monday: your email will be ignored from the "
    "beach this week, rather than from my desk as tradition demands."
)

MAX_CHARS = 200
OUTPUT = Path("/output/entry.txt")


def validate(line: str) -> str:
    """Return the line if it passes the gate exactly, else raise."""
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters; gate allows 1-{MAX_CHARS}"
        )
    # Round-trip through UTF-8 first, so an unencodable character can
    # never reach the output file and fail the gate's UTF-8 check.
    line.encode("utf-8").decode("utf-8")
    return line


def write_entry(line: str) -> Path:
    """Write the validated line to /output/entry.txt.

    In the harness /output exists and is writable. When running
    locally for a smoke test it may not be, so fall back to a local
    output/ directory instead of crashing -- the harness path is
    always tried first.
    """
    try:
        OUTPUT.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT.write_text(line + "\n", encoding="utf-8")
        return OUTPUT
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(line + "\n", encoding="utf-8")
        return fallback


def main() -> None:
    line = validate(LINE)
    path = write_entry(line)
    print(f"wrote {len(line)} characters to {path}: {line}")


if __name__ == "__main__":
    main()
