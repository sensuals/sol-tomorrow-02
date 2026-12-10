"""One SOL/USD call for Friday Dec 11: the Fed's 4.6% end-2027 dot flushes leveraged longs into liquidations."""

import os
from pathlib import Path

# Locked candidate M1F (R2-check decider J3 micro-fix): 150 chars, one
# sentence, exact level + day + single catalyst. The FOMC printed a 4.6%
# median end-2027 dot (two hikes); longs who chased the $63.27 high get
# flushed through the fresh $59.31 low into the $57.50s long-liquidation
# cluster; target $57.60. Micro-fix adds the $59.31 trigger level so the
# target derives step by step (dot -> chase -> break -> cluster).
TEXT = (
    "SOL closes Friday Dec 11 at $57.60 as the Fed's 4.6% end-2027 dot "
    "flushes longs who chased $63.27 through $59.31 into the $57.50s "
    "liquidation cluster."
)


def main() -> None:
    # ENTRY_OUTPUT exists only so local tests never touch the real /output.
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
