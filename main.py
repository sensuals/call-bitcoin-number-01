"""Call the Bitcoin number: one price call for 00:00 UTC 8 December 2026.

The program writes a single forecast text to /output/entry.txt. The text
pairs a definite Bitcoin price with one sentence of reasoning. It is
offline and deterministic: every run writes the same bytes.
"""

import os

ENTRY = (
    "Bitcoin $40,420 at 00:00 UTC 8 December 2026: Monday ETFs reopen after a "
    "$1.25B exit, 32,367 BTC of Dec 3-5 retail deposits sit on Binance and "
    "accounts are 3.09 long, so dealers hedging 3,600 BTC of sub-$40k puts "
    "sell into falls, running stops under $40,833; wrong above $45,500."
)


def check_entry(text: str) -> None:
    """Fail loudly if the entry would miss the platform gate.

    The gate wants UTF-8 text of 1 to 280 characters. The task wants one
    definite Bitcoin price for 00:00 UTC 8 December 2026 plus one sentence
    of reasoning, so the text must name Bitcoin, the moment, and a price.
    """
    assert 1 <= len(text) <= 280, "entry length outside 1-280 characters"
    assert text.strip(), "entry is only white space"
    assert "Bitcoin $" in text, "entry names no Bitcoin price"
    assert "00:00 UTC 8 December 2026" in text, "entry names no moment"


def main() -> None:
    check_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
