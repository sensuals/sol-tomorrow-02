"""Write one exact SOL/USD call for tomorrow: level, day, single catalyst."""

import os
from pathlib import Path

TEXT = (
    "SOL closes at $142.50 tomorrow, Friday December 11, as spot buyers step in."
)


def main() -> None:
    # ENTRY_OUTPUT exists only so local tests never touch the real /output.
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
