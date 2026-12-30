#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Call Dana

Deterministic, offline, standard library only. Writes the one-sentence
entry to /output/entry.txt, honouring MAKEFUN_OUTPUT_DIR, falling
back to ./output locally.
"""

import os
from pathlib import Path

LINE = "You gave our spare to Dana, then blamed us for nine years in your coat pocket, so at 8:04 we locked in and left you to call her."
LIMIT = 200


def main() -> None:
    assert 1 <= len(LINE) <= LIMIT, len(LINE)
    assert "\n" not in LINE
    assert LINE.endswith(".") and LINE.count(".") == 1
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(Path(env_dir))
    candidates.extend([Path("/output"), Path("output")])
    for base in candidates:
        try:
            base.mkdir(parents=True, exist_ok=True)
            (base / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
            print(LINE)
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt")


if __name__ == "__main__":
    main()
