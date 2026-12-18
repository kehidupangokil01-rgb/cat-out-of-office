#!/usr/bin/env python3
"""Entry program for the Cat's Out-of-Office bounty."""

import os

ENTRY = "Out of office: my human left Monday, so I promoted myself, ate her fern, and told the sitter, 'You're staff now.' Urgent email will be reviewed after my 14-hour nap; the fern sends its regards."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
