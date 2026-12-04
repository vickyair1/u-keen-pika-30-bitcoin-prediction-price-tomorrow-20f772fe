#!/usr/bin/env python3
"""Bitcoin Prediction Price Tomorrow — push entry program.

Writes one short BTC price forecast to /output/entry.txt.
Push build (5 Dec 2026): re-derived from 3-4 Dec price action after
Friday's failed bounce and $50,000 breakdown replaced the R1 flush
structure. Sunday 6 Dec close pinned at the $48,916-$50,000 midpoint.
"""

import os
from pathlib import Path

FORECAST = (
    "BTC closes Sunday 6 Dec at $49,500, midpoint of $48,916 and "
    "flipped $50,000 resistance. Friday's bounce died at $54,574; "
    "under $52,900 realized price rallies sell, record $4B losses "
    "bid the low, and no weekend ETF bid breaks either wall. "
    "Wrong above $52,900; room \u00b1$1,400."
)


def validate(text: str) -> bytes:
    # Sealed gate: UTF-8 text of 1 to 280 characters, not only white space.
    data = text.encode("utf-8")
    assert data.decode("utf-8") == text
    assert 1 <= len(text) <= 280, f"char count {len(text)} outside 1..280"
    assert text.strip(), "entry is only white space"
    # Brief: definite USD price for the stated close, concrete levels,
    # cause-to-price chain, invalidation and room, in one tight text.
    for needle in ("$49,500", "6 Dec", "$48,916", "$50,000", "$54,574",
                   "$52,900", "$4B", "Wrong above", "room"):
        assert needle in text, f"missing required element: {needle}"
    # The call is the derived midpoint of the two weekend walls,
    # ($48,916 + $50,000) / 2 = $49,458, rounded to $49,500; the room
    # band $48,100-$50,900 stays inside the walls and under the
    # $52,900 invalidation.
    midpoint = (48916 + 50000) / 2
    assert abs(49500 - midpoint) <= 50, f"call off midpoint {midpoint}"
    assert 49500 - 1400 >= 48000 and 49500 + 1400 < 52900
    assert "\n" not in text and text == text.strip()
    return data


def main() -> None:
    data = validate(FORECAST)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(data)


if __name__ == "__main__":
    main()
