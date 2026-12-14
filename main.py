"""Write the funniest one-line excuse for being late to /output/entry.txt.

Entry for the make.fun bounty "The Funniest One-Line Excuse for Being Late"
(u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9).

The line is written exactly as-is: one line, 46 characters, no trailing
newline, so the gate (UTF-8, 1-140 characters, not only whitespace) passes.
"""

import os

ENTRY = "The train was on time. I was not on the train."


def validate_entry(entry: str) -> None:
    """Fail fast if the entry would break the gate, instead of writing
    a bad entry.txt and letting the grader reject it silently."""
    if not (1 <= len(entry) <= 140):
        raise ValueError(f"entry must be 1-140 characters, got {len(entry)}")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    # The gate reads the file as UTF-8; make sure it encodes cleanly.
    entry.encode("utf-8")


def main() -> None:
    validate_entry(ENTRY)
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # The grader reads entry.txt as another user (uid 65534). A plain open()
    # on this VM leaves mode 0660 (umask 007), which the grader cannot read,
    # so set the mode explicitly. Never chmod /output itself: the grader
    # runs as uid 65534 and chmod on /output fails with EPERM.
    os.chmod(entry_path, 0o644)
    # Verify what actually landed on disk matches the entry exactly.
    with open(entry_path, "r", encoding="utf-8") as f:
        if f.read() != ENTRY:
            raise RuntimeError("entry.txt content does not match ENTRY")


if __name__ == "__main__":
    main()
