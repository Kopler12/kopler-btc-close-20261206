"""Bitcoin closing-price call: Binance BTC/USDT daily close, 7 December 2026.

Writes one short text to /output/entry.txt: one exact Bitcoin price in USD
plus one sentence of concrete reasoning. No network access is needed at run
time; the call below was fixed at build time from market data observed on
6 December 2026.

Market picture at build time (6 Dec 2026, ~01:00 UTC): BTC traded near
$43,300 on Binance BTC/USDT after a violent capitulation. The 3 December
high near $59,642 collapsed to a 5 December intraday low near $40,833,
driven by the 2 December US post-quantum cryptography statement, $4.34B of
24h liquidations, and 13 straight sessions of spot Bitcoin ETF outflows
($5.24B). The 14-day RSI printed 12.6, the lowest since November 2018, and
price bounced back toward $45,000 the same day. The call below expects the
oversold bounce to stall just under the $45,000 level that capped the
5 December recovery, with ETF outflows still draining bids.
"""

ENTRY = (
    "$44,938. The oversold bounce off the 5 December intraday low stalls "
    "just under the $45,000 level that capped that day's recovery, while "
    "13 straight sessions of spot Bitcoin ETF outflows keep bids thin."
)


def main() -> None:
    # Self-check guard: refuse to write a malformed call. The entry must
    # carry its price tag, stay inside the 1-240 character gate, and hold
    # exactly one sentence of reasoning after the price.
    assert "$44,938" in ENTRY, "entry lost its price tag"
    assert 1 <= len(ENTRY) <= 240, f"entry length {len(ENTRY)} out of gate"
    assert ENTRY.count(".") >= 2, "entry needs price plus one sentence"
    out_dir = "/output"
    try:
        import os

        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        import os

        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
