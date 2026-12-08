#!/usr/bin/env python3
"""BTC Tomorrow: one sharp price call for tomorrow.

Reads the calendar date at runtime, picks the call that matches
tomorrow (FOMC decision on 2026-12-09, US CPI release on 2026-12-10,
breakout fallback otherwise), and writes exactly two sentences to
/output/entry.txt: one direction, one price path/target, one named
near-term catalyst with its mechanism, one exact invalidation price.

Levels are anchored to the OKX BTC-USDT spot price observed at build
time (2026-12-08 ~08:08 CST): last $47,447.8, 24h range
$45,876.5-$48,764. The grading sandbox has no network, so the anchors
are embedded here and the program stays deterministic and fully
self-contained (standard library only).
"""

import os
from datetime import date, datetime, timedelta, timezone

# Price anchors observed on OKX (BTC-USDT spot) at build time.
LAST_PRICE = 47448
LOW_24H = 45876
HIGH_24H = 48764

# One call per tomorrow-date, keyed by (month, day). Each call is two
# sentences: the thesis, then the exact invalidation.
CALLS = {
    (12, 9): (
        "Tomorrow BTC rallies to $50,000 as the FOMC rate decision lands "
        "dovish and rate-cut repricing pulls risk capital into BTC. "
        "The call is dead if BTC closes below $45,876."
    ),
    (12, 10): (
        "Tomorrow BTC falls to $44,000 as a hot US CPI print kills the "
        "December rate-cut trade and forces leveraged longs to unwind. "
        "The call is dead if BTC trades above $48,764."
    ),
}

FALLBACK_CALL = (
    "Tomorrow BTC breaks above $48,764 and runs to $50,000 as stops "
    "stacked above the overnight high trigger momentum buying into the "
    "breakout. The call is dead if BTC trades below $45,876."
)


def pick_call(tomorrow: date) -> str:
    """Return the sharp call for the given tomorrow date."""
    return CALLS.get((tomorrow.month, tomorrow.day), FALLBACK_CALL)


def main() -> None:
    tomorrow = datetime.now(timezone.utc).date() + timedelta(days=1)
    text = pick_call(tomorrow)
    assert 1 <= len(text) <= 400, f"entry length {len(text)} out of gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)
    print(f"chars: {len(text)}")


if __name__ == "__main__":
    main()
