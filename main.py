#!/usr/bin/env python3
"""One Sentence: The Lie You Tell Yourself Every Morning.

Writes the entry line to /output/entry.txt when that directory is
writable, otherwise falls back to a local output/entry.txt.
Pure standard library, deterministic, no network, no randomness.
"""

from pathlib import Path

LINE = (
    "I eat toast over the sink and tell myself tomorrow I'll sit down "
    "with a plate, like the person I keep meaning to become."
)


def validate(line: str) -> None:
    """Enforce the bounty gate: one sentence, 1-240 characters.

    Raises ValueError if the line would not pass the gate, so a future
    edit fails loudly instead of writing an invalid entry.
    """
    if not 1 <= len(line) <= 240:
        raise ValueError(f"entry must be 1-240 characters, got {len(line)}")
    if line != line.strip() or "\n" in line:
        raise ValueError("entry must be a single line without padding")
    terminators = [ch for ch in line if ch in ".!?"]
    if len(terminators) != 1 or line[-1] not in ".!?":
        raise ValueError("entry must be exactly one sentence")
    line.encode("utf-8")  # must be encodable as UTF-8


def write_entry() -> Path:
    """Write LINE (plus a trailing newline) and return the path used."""
    candidates = [Path("/output/entry.txt"), Path("output/entry.txt")]
    last_error = None
    for target in candidates:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(LINE + "\n", encoding="utf-8")
            return target
        except OSError as exc:  # e.g. /output not writable locally
            last_error = exc
    raise last_error


def main() -> None:
    validate(LINE)
    path = write_entry()
    print(f"Wrote {len(LINE)}-character entry to {path}")


if __name__ == "__main__":
    main()
