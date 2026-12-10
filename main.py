"""Write the one-line joke entry for the Phone Dies at 1% bounty."""

import os
from pathlib import Path

ENTRY = 'My phone died at 1% while I typed "on my way" — technically, I never finished lying.'


def main() -> None:
    """Write ENTRY plus a trailing newline to entry.txt."""
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    destination.mkdir(parents=True, exist_ok=True)
    output_path = destination / "entry.txt"
    output_path.write_text(f"{ENTRY}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
