"""Emit the single-line pitch for this entry.

The program stores one fixed sentence in a UTF-8 text file so the
submission can be graded on that line alone. Everything here relies
only on the standard library and behaves identically on every run.

The pitch: EXHIBIT A — the player is the murder weapon, tampering with
its own evidence (prints, blood, forensics) to convict its wielder
before the court melts it down.
"""

from __future__ import annotations

import os
from pathlib import Path

# The pitch itself, split across adjacent literals for readability.
PITCH_LINE = (
    "EXHIBIT A: you're the murder weapon — plant prints, hide blood, "
    "fool the forensics: convict the hands that held you, or be melted down."
)

# Name of the artifact expected by the grader.
ARTIFACT_NAME = "entry.txt"

# Environment variable that may redirect where the artifact lands.
OUTPUT_DIR_ENV = "MAKEFUN_OUTPUT_DIR"

# Fallback destination when the environment says nothing.
DEFAULT_OUTPUT_DIR = "/output"


def check_pitch(candidate: str) -> None:
    """Reject any pitch that breaks the one-line contract.

    Rules enforced here: the text must hold between one and one
    hundred forty characters, must encode cleanly as UTF-8, must
    carry no padding at either end, and must stay on a single line.
    Any breach raises immediately so a bad line can never be shipped.
    """
    size = len(candidate)
    if size < 1 or size > 140:
        raise ValueError(f"pitch length {size} outside allowed range 1..140")

    # Encoding probe: surrogates or stray code points fail here.
    candidate.encode("utf-8", errors="strict")

    if candidate != candidate.strip():
        raise ValueError("pitch must not begin or end with whitespace")

    if "\n" in candidate or "\r" in candidate:
        raise ValueError("pitch must not contain line-break characters")


def resolve_destination() -> Path:
    """Work out the full path of the artifact to produce."""
    chosen = os.environ.get(OUTPUT_DIR_ENV, DEFAULT_OUTPUT_DIR)
    folder = Path(chosen)
    folder.mkdir(parents=True, exist_ok=True)
    return folder / ARTIFACT_NAME


def run() -> None:
    """Validate the pitch, then persist it byte for byte."""
    check_pitch(PITCH_LINE)
    target = resolve_destination()
    # Write raw bytes so no newline translation can sneak in.
    target.write_bytes(PITCH_LINE.encode("utf-8"))


if __name__ == "__main__":
    run()
