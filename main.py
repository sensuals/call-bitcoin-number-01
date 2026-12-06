"""Call the Bitcoin number: one price call for 00:00 UTC 8 December 2026.

The program writes a single forecast text to /output/entry.txt. The text
pairs a definite Bitcoin price with one sentence of reasoning. It is
offline and deterministic: every run writes the same bytes.
"""

import os

ENTRY = (
    "Bitcoin $46,240 at 00:00 UTC 8 December 2026: Monday's U.S. session "
    "retests the $42,000 shelf that held twice, and short covering through "
    "the $45,500 Dec 4 close lifts price about 7% before sellers cap it "
    "under $46,500."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
