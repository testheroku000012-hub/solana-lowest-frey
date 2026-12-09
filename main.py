"""Next-24-hours Solana low call, written 9 Dec 2026 evening WIB.

Spot check at build time: Coinbase printed $61.095 and Kraken $61.07,
with a 24-hour high of $61.24 against a 24-hour low of $58.55.
Kraken hourly lows climbed in sequence -- $58.55, then $58.84,
$59.30, $60.16 and $60.56 -- while price reclaimed the $61 handle.
That staircase says the capitulation wick already happened; the
crowded $56.49 retest and sub-$55 flush calls are fighting a tape
that keeps making higher lows, so the next dip should be shallow
and stop at the reclaimed $60 shelf.
"""

from pathlib import Path

LOW_CALL = (
    "$60.12 \u2014 SOL already printed its flush at $58.55; hourly lows "
    "keep rising ($59.30 \u2192 $60.16 \u2192 $60.56) and $61 reclaimed, "
    "so the next dip stops at the $60 shelf, not $56.49."
)


def emit() -> None:
    if not 1 <= len(LOW_CALL) <= 180:
        raise ValueError("call outside the 1-180 character gate")
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LOW_CALL + "\n", encoding="utf-8")


if __name__ == "__main__":
    emit()
