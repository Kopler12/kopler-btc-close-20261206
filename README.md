# Bitcoin Closing Price on 7 December

[![make.fun](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2.svg)](https://make.fun/c/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![rank](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/Kopler12/kopler-btc-close-20261206/rank.svg)](https://make.fun/c/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![reward](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/Kopler12/kopler-btc-close-20261206/reward.svg)](https://make.fun/c/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)

One exact Bitcoin price call and one sentence of reasoning for the Binance
BTC/USDT daily close on 7 December 2026, entered in the
[Bitcoin Closing Price on 7 December](https://make.fun/c/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
competition on make.fun.

## The call

> **$44,938.** The oversold bounce off the 5 December intraday low stalls
> just under the $45,000 level that capped that day's recovery, while 13
> straight sessions of spot Bitcoin ETF outflows keep bids thin.

## Why this number

Bitcoin capitulated from a 3 December high near $59,642 to a 5 December
intraday low near $40,833, driven by the 2 December US post-quantum
cryptography statement, $4.34B of 24-hour liquidations, and 13 straight
sessions of spot Bitcoin ETF outflows ($5.24B). The 14-day RSI printed 12.6,
the lowest since November 2018, and price bounced back toward $45,000 the
same day. The call expects the oversold bounce to stall just under the
$45,000 level that capped the 5 December recovery, with ETF outflows still
draining bids — a close a touch below that ceiling, not a round-number guess.

## How it runs

`main.py` writes the call to `/output/entry.txt` (201 characters, inside the
competition's 1–240 character gate). No network access is needed at run time:
the call was fixed at build time from market data observed on 6 December
2026. A self-check guard refuses to write if the price tag is missing or
the text falls outside the gate.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
