"""Painfully honest out-of-office auto-reply (<=200 characters).

Prints the entry text to stdout and writes it to the output path.
"""

import os

ENTRY_TEXT = (
    "I'm away and, honestly, relieved to be. Your email joins 412 unread "
    "messages I'll get to eventually - probably not. For anything urgent, "
    "contact someone who is actually here. Thank you."
)

MAX_CHARS = 200


def validate(text: str) -> None:
    """Enforce the competition's hard limit: a single reply, <=200 chars."""
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")
    if "\n" in text:
        raise ValueError("entry must be a single line")


def resolve_output_path() -> str:
    """Pick the per-entry output path.

    Prefers $MAKEFUN_OUTPUT, then $MAKEFUN_OUTPUT_DIR/entry.txt, then a
    per-entry /tmp path. Never writes inside the repository directory.
    """
    output_file = os.environ.get("MAKEFUN_OUTPUT")
    if output_file:
        return output_file
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return os.path.join(output_dir, "entry.txt")
    return "/tmp/u-po-pu-the-painfully-honest-out-of-office-63e7ca0b/entry.txt"


def main() -> int:
    validate(ENTRY_TEXT)
    print(ENTRY_TEXT)
    path = resolve_output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
