#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

Writes a one-to-two-sentence BTC call for tomorrow (Dec 9, 2026) to
/output/entry.txt. The call is dated and reasoned from the live market
as of Dec 8, 2026: BTC ~$47,170, recovering from the Dec 5 washout low
near $40,833, with the Fed decision imminent and institutional
post-quantum backing (BlackRock, Fidelity, Coinbase) in the news.
"""

import os

def build_entry() -> str:
    """Assemble the call from its three committed parts."""
    direction = (
        "Tomorrow (Dec 9) BTC grinds higher toward $49,500 as pre-Fed "
        "rate-cut positioning and the BlackRock-Fidelity-Coinbase "
        "post-quantum backing keep buyers defending the $45,900 base "
        "after the Dec 5 washout to $40,833."
    )
    catalyst = ""  # catalyst folded into the thesis sentence above
    invalidation = "The call is dead on a daily close below $45,850."
    return " ".join(p for p in [direction, catalyst, invalidation] if p)


ENTRY = build_entry()


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
