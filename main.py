"""Rapid BTC Call Sprint — one-line BTC call.

Writes a single committed Bitcoin price call to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

The call is derived from the 3-4 Dec 2026 flush:
- Flush range: $59,640.77 (3 Dec high) -> $41,500.79 (4 Dec low).
- 4 Dec closed at $45,499.68 on the heaviest volume of the flush
  (858.8 BTC) — a +9.6% bounce off the low. That is a capitulation
  print, not a dead bounce.
- The 38.2% retracement of the flush range is $48,430. The call
  targets $48,400, just below that level, by Sunday (6 Dec).
- Invalidation, named in the line itself: a break of $41,500.
"""

import hashlib
import os

# Live market data (Binance daily klines + CoinGecko, re-fetched 5 Dec 2026
# ~08:02 WIB; BTC $44,137, 24h low $42,615 — still above $41,500).
FLUSH_HIGH = 59640.77    # 3 Dec 2026 high
FLUSH_LOW = 41500.79     # 4 Dec 2026 low (capitulation)
CLOSE_4DEC = 45499.68    # 4 Dec 2026 close
CAPITULATION_VOLUME_BTC = 858.8  # 4 Dec volume, heaviest of the flush


def retracement_382(high, low):
    """38.2% Fibonacci retracement of a high->low range."""
    return low + 0.382 * (high - low)


def bounce_pct(close, low):
    """Percentage bounce from the low to the close."""
    return (close - low) / low * 100.0


def build_entry():
    retrace = retracement_382(FLUSH_HIGH, FLUSH_LOW)
    bounce = bounce_pct(CLOSE_4DEC, FLUSH_LOW)
    target = int(retrace) - 30  # just below the 38.2% level: $48,400
    return (
        "BTC reclaims ${target:,} by Sunday: "
        "${low:,} was capitulation ({vol} BTC, +{bounce:.1f}% to ${close:,}); "
        "38.2% retrace of ${high:,}->${low:,} is ${retrace:,}. "
        "Dead if ${low:,} breaks."
    ).format(
        target=target,
        low=int(FLUSH_LOW),
        vol=int(CAPITULATION_VOLUME_BTC),
        bounce=bounce,
        close=int(CLOSE_4DEC),
        high=int(FLUSH_HIGH),
        retrace=int(retrace),
    )


def validate_entry(text):
    """Gate check, mirroring the sealed scorer: UTF-8 text of 1-160
    characters, not only whitespace, a single line, no trailing newline,
    no carriage return."""
    assert isinstance(text, str), "entry must be text"
    assert text.strip(), "entry must not be only whitespace"
    assert 1 <= len(text) <= 160, "entry must be 1-160 characters"
    assert "\n" not in text, "entry must be a single line"
    assert "\r" not in text, "entry must not contain a carriage return"
    encoded = text.encode("utf-8")
    assert 1 <= len(encoded) <= 160, "entry must be 1-160 bytes"
    return encoded


def main():
    text = build_entry()
    encoded = validate_entry(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(encoded)
    print("chars:", len(text), "bytes:", len(encoded))
    print("sha256:", hashlib.sha256(encoded).hexdigest())
    print(text)


if __name__ == "__main__":
    main()
