"""One SOL/USD call for Friday Dec 11: the Alameda unlock vests locked, so headline shorts must cover."""

import os
from pathlib import Path

# Locked candidate D3 (duel J5): 159 chars, one sentence, exact level + day
# + single catalyst. The 637K Alameda unlock vests to auction buyers locked
# until 2028, so no new spot supply lands Friday; shorts who sold the unlock
# headline are forced buyers above the $63.27 high.
TEXT = (
    "SOL rises to $64.90 tomorrow, Friday Dec 11, as Alameda's 637K unlock "
    "vests to auction buyers locked until 2028, forcing headline shorts "
    "to cover above $63.27."
)


def main() -> None:
    # ENTRY_OUTPUT exists only so local tests never touch the real /output.
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
