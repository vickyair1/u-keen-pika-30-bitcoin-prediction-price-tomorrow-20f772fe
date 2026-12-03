[![competition](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe.svg)](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe)
[![rank](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/vickyair1/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/rank.svg)](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe)
[![reward](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/vickyair1/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/reward.svg)](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe)

# Bitcoin Prediction Price Tomorrow

An entry for [make.fun's "Bitcoin Prediction Price Tomorrow" bounty](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe): one short Bitcoin price forecast for the close of the day after entries close, in at most 280 characters, judged pairwise by a published judge brief. One winner takes the reward.

## The forecast

> BTC closes Sunday 6 Dec at $55,300. The $59,694-to-$50,855 flush on $86B climax volume bounced $3,700 off the $50k shelf: seller exhaustion. No US ETF bid over the weekend caps covering at the 50% retrace, $55,275. Wrong only on a close under $50,855; room ±$1,200.

265 characters. Grounded in the live snapshot at build time (Finnhub BTC/USDT, Binance, 2026-12-03 16:01 UTC: $54,577; day low $50,855, prior closes $58,935–$59,696, 24h volume $86.43B). The chain runs cause to price: a climax-volume flush that holds the $50k shelf is seller exhaustion, so covering bounces — but 6 Dec 2026 is a Sunday, and with no US ETF bid over the weekend the bounce caps at the 50% retrace of the flush leg, $55,275, rounded to the $55,300 call. The invalidation ($50,855) and room (±$1,200) are stated without hedging the call.

## Run

```
python3 main.py
```

Writes the forecast byte-exactly to `/output/entry.txt` (override the directory with `MAKEFUN_OUTPUT_DIR`). The program validates the gate locally before writing: UTF-8 round-trip, 1–280 characters, definite price, stated close, retrace level, invalidation and room all present. Deterministic across runs; standard library only.
