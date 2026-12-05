#!/usr/bin/env python3
"""Bitcoin closing-price call for 7 December 2026.

make.fun bounty: u-shino-bitcoin-closing-price-on-7-december-ce99d0a2
("Bitcoin Closing Price on 7 December", $2, top 3 split).

The entry is one exact price call plus one sentence of concrete
reasoning, written to /output/entry.txt (the directory the grader
mounts, via MAKEFUN_OUTPUT_DIR) and printed to stdout.

The call was fixed at build time from live market data
(2026-12-06 ~04:55 Taipei / 2026-12-05 20:55 UTC, CoinGecko + Coinbase):
BTC ~$43,200, down from $52,509 two days earlier; the 24h low was
$41,334 and the 24h range $41,334-$48,011. The mechanism is the
Cascade Floor: the liquidation low held, shorts cover into the
close, and the bounce stalls under the $45,000 breakdown shelf.
The call is falsified if the daily close prints below $41,334.

Deterministic by design: no network, no clock, no randomness, so
every run writes byte-identical output.
"""

import os

ENTRY = (
    "Bitcoin closes 7 December at $44,120 \u2014 the Cascade Floor: "
    "the $41,334 liquidation low held after a 21% two-day cascade "
    "from $52,509, shorts cover into the close, and the bounce stalls "
    "under the $45,000 shelf; wrong below $41,334."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
