#!/usr/bin/env python3
"""Bitcoin Prediction Price Tomorrow — entry program.

Writes one short BTC price forecast to /output/entry.txt.
"""

import os
from pathlib import Path

FORECAST = (
    "BTC closes Sunday 6 Dec at $55,300. The $59,694-to-$50,855 flush "
    "on $86B climax volume bounced $3,700 off the $50k shelf: seller "
    "exhaustion. No US ETF bid over the weekend caps covering at the "
    "50% retrace, $55,275. Wrong only on a close under $50,855; "
    "room \u00b1$1,200."
)


def validate(text: str) -> bytes:
    # Sealed gate: UTF-8 text of 1 to 280 characters, not only white space.
    data = text.encode("utf-8")
    assert data.decode("utf-8") == text
    assert 1 <= len(text) <= 280, f"char count {len(text)} outside 1..280"
    assert text.strip(), "entry is only white space"
    # Brief: definite USD price for the stated close, reasoning,
    # invalidation and room, in one tight text.
    for needle in ("$55,300", "6 Dec", "$50,855", "50% retrace",
                   "Wrong only", "room"):
        assert needle in text, f"missing required element: {needle}"
    assert "\n" not in text and text == text.strip()
    return data


def main() -> None:
    data = validate(FORECAST)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(data)


if __name__ == "__main__":
    main()
