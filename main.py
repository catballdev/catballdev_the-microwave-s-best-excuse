"""Entry runner for "The Microwave's Best Excuse" competition.

Reads the single-line submission from ``line.txt`` alongside this script and
writes a byte-identical, world-readable ``entry.txt`` to the output directory.
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the configured output directory, defaulting to /output."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    # Fall back to /output when MAKEFUN_OUTPUT_DIR is unset or empty.
    return Path(configured or "/output")


def main() -> None:
    """Copy line.txt into entry.txt inside the resolved output directory."""
    # Anchor to main.py's directory so running from another CWD still finds line.txt.
    source_path = Path(__file__).resolve().parent / "line.txt"
    entry_bytes = source_path.read_bytes()

    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    output_path = output_dir / "entry.txt"
    # Write raw bytes to preserve exact UTF-8 encoding and line endings deterministically.
    output_path.write_bytes(entry_bytes)
    # Ensure world-readable permissions regardless of the caller's umask.
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
