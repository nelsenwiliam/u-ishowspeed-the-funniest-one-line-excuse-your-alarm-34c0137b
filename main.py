"""The alarm clock confesses: it rehearsed the excuse instead of ringing."""
import os
from pathlib import Path

LINE = (
    "I set myself for 7, woke at 7:40, and spent the difference "
    "rehearsing this excuse in the mirror of your phone."
)
LIMIT = 160


def validate(text):
    """One English line, inside the character gate, no links."""
    if not 1 <= len(text) <= LIMIT:
        raise ValueError("line outside the 160 character gate")
    if "\n" in text:
        raise ValueError("one line only")
    if "http" in text or "www." in text:
        raise ValueError("no links")
    return text.strip()


def main():
    dest = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(validate(LINE), encoding="utf-8")
    print(dest.read_text(encoding="utf-8"))


if __name__ == "__main__":
    main()
