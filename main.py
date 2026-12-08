"""One-line call: Solana's lowest price in the next 24 hours.

Market read at build time (8 Dec 2026, ~21:58 WIB): SOL traded near
$59.20 after a 24-hour slide from a $62.20 high to a $58.63 low
(Coinbase/Kraken spot, CoinGecko -2.2% on the day). The $58.63 low
was tested twice inside 48 hours, hourly highs kept stepping down
($60.33, then $59.82), and the average hourly range was about $0.73,
so one more stop-hunting flush through that double low is the
highest-conviction path before any real bounce.
"""

import os

CALL = (
    "$57.84 — SOL sweeps the stops under $58.63's double low; "
    "lower highs at $60.33 say sellers own every bounce until that flush prints."
)


def main() -> None:
    # The gate accepts 1 to 180 UTF-8 characters; keep the call inside it.
    assert 1 <= len(CALL) <= 180
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(CALL + "\n")


if __name__ == "__main__":
    main()
