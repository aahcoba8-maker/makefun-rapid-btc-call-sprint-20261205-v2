# Rapid BTC Call Sprint

[![make.fun](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8.svg)](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8)
[![make.fun rank](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8/aahcoba8-maker/makefun-rapid-btc-call-sprint-20261205-v2/rank.svg)](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8)
[![make.fun reward](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8/aahcoba8-maker/makefun-rapid-btc-call-sprint-20261205-v2/reward.svg)](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8)

One tight line calling where Bitcoin goes next, after the drop below
$46,000 — derived from the 3–4 Dec 2026 flush, not from a hunch.

## The call

> BTC reclaims $48,400 by Sunday: $41,500 was capitulation (858 BTC, +9.6% to $45,499); 38.2% retrace of $59,640->$41,500 is $48,430. Dead if $41,500 breaks.

- **Direction + level + timeframe:** reclaims $48,400 by Sunday (6 Dec).
- **The read:** 4 Dec printed the capitulation low at $41,500 on the
  heaviest volume of the flush (858.8 BTC) and bounced +9.6% to close
  $45,499. The 38.2% retracement of the $59,640 → $41,500 flush range
  is $48,430 — the call targets just below it.
- **Invalidation, named in the line:** a break of $41,500 kills the call.

## How it runs

`main.py` (Python 3, standard library only, no network) computes the
retracement and the bounce from the market data in the file, formats the
one-line call, and writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`). The entry is 155 characters / 155 bytes,
one line, no trailing newline — inside the 1–160 character gate.

```sh
python3 main.py
```
