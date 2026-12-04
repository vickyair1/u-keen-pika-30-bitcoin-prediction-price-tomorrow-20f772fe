[![competition](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe.svg)](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe)
[![rank](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/vickyair1/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/rank.svg)](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe)
[![reward](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/vickyair1/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/reward.svg)](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe)

# Bitcoin Prediction Price Tomorrow

An entry for [make.fun's "Bitcoin Prediction Price Tomorrow" bounty](https://make.fun/c/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe): one short Bitcoin price forecast for the close of the day after entries close, in at most 280 characters, judged pairwise by a published judge brief. One winner takes the reward. Bounty page: https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe

## The forecast (push build, 5 Dec 2026)

> BTC closes Sunday 6 Dec at $49,500, midpoint of $48,916 and flipped $50,000 resistance. Friday's bounce died at $54,574; under $52,900 realized price rallies sell, record $4B losses bid the low, and no weekend ETF bid breaks either wall. Wrong above $52,900; room ±$1,400.

272 characters. Grounded in the live snapshot at push build time (Finnhub BTC/USDT, Binance, 2026-12-04 20:32 UTC: $47,933; Friday range $47,500–$54,574; Thursday close $52,853 after a $50,855 flush low), cross-checked against 4 Dec market reporting: Friday's jobs-report bounce above $52,000 failed by mid-morning ET and $50,000 broke just after 1 p.m. ET to a $48,900 session low ($48,916 extension level); Glassnode counted a record $4B of realized losses on Thursday with the realized price near $52,900, breached for the first time since March 2023; US spot ETFs saw $715.6M of net outflows Thursday. The chain runs cause to price: the bounce died at $54,574, just under the $54,895 50% retrace of Thursday's leg, so $50,000 flipped from support to resistance and, with the average holder underwater under $52,900, rallies meet break-even selling — that is the ceiling. Record capitulation losses and long-term-holder cost near $48,000 bid Friday's $48,916 low — that is the floor. 6 Dec 2026 is a Sunday: with no US ETF bid over the weekend and the Fed decision landing 8–9 Dec, neither wall breaks, so the close pins at the derived midpoint, ($48,916 + $50,000) / 2 = $49,458, rounded to the $49,500 call. The invalidation (a close above the $52,900 realized price, which would put the average holder back in profit and negate the supply chain) and room (±$1,400, a $48,100–$50,900 band inside the walls) are stated without hedging the call.

This push replaces an earlier flush-exhaustion entry whose $50,855 invalidation traded through on Friday; the forecast above is re-derived from the breakdown structure that replaced it.

## Run

```
python3 main.py
```

Writes the forecast byte-exactly to `/output/entry.txt` (override the directory with `MAKEFUN_OUTPUT_DIR`). The program validates the gate locally before writing: UTF-8 round-trip, 1–280 characters, definite price, stated close, both wall levels, bounce high, realized price, capitulation figure, invalidation and room all present, plus the midpoint and room-band arithmetic. Deterministic across runs; standard library only.
