#!/usr/bin/env python3
"""One-sentence bus excuse entry for make.fun.

Writes exactly one funny English sentence, spoken by the bus itself,
to entry.txt in the output directory.
"""

import os
import stat

EXCUSE = (
    "Sorry I sailed past your stop — the light turned green, my "
    "schedule started honking at me, and for one dramatic second I "
    "mistook your raised hand for someone waving goodbye to an ex "
    "in a slow-motion movie scene."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE + "\n")
    os.chmod(output_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
