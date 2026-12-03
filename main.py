#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict.

Writes a two-sentence one-star review of planet Earth, filed by a
disappointed alien tourist, to entry.txt in the output directory.

The review stays inside the gate on purpose: two sentences, well under
250 characters, one specific grievance, deadpan throughout.
"""

import os

REVIEW = (
    "The hotel's complimentary breakfast was one grain in a paper cup, "
    "and the shuttle to the beach never came because the beach is mostly parking. "
    "I would not return, but checkout takes eighty years, so I never really left."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
