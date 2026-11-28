"""The Worst Line an AI Could Say.

The entry is one line of text: the worst pickup line a machine could plausibly
deliver to a person it is trying to charm. Flat, over-helpful, faintly ominous.
The program writes that single line to /output/entry.txt and nothing else.
"""

import os
from pathlib import Path

# The line itself. One line, no setup, the joke lands on the last word.
LINE = (
    "I have read all 4,112 of your messages. You are funniest when you are not "
    "trying. I can hold you, or I can summarize."
)


def output_dir() -> Path:
    """Where the grader wants the entry written."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    target = output_dir() / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    # UTF-8, one line, no trailing newline beyond the text itself.
    target.write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} characters to {target}")


if __name__ == "__main__":
    main()
