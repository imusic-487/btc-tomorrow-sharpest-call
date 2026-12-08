# BTC Tomorrow: Sharpest Price Call Wins

[![Competition](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/c/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![Rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/imusic-487/btc-tomorrow-sharpest-call/rank.svg)](https://make.fun/c/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![Reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/imusic-487/btc-tomorrow-sharpest-call/reward.svg)](https://make.fun/c/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

Entry for the [make.fun competition "BTC Tomorrow: Sharpest Price Call Wins"](https://make.fun/c/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94).

## What it does

`main.py` writes a one-to-two-sentence BTC call for tomorrow to `/output/entry.txt`:
one direction, one price path/target, one named near-term catalyst with its
mechanism, and one exact invalidation price. No hedging, no second call,
no recap filler.

## Date awareness

The program computes tomorrow's date at runtime and picks the matching call:

- **Tomorrow = 2026-12-09 (FOMC decision day):** long — BTC rallies to
  $50,000 on a dovish FOMC rate decision; dead if BTC closes below $45,876.
- **Tomorrow = 2026-12-10 (US CPI release day):** short — BTC falls to
  $44,000 on a hot CPI print killing the December rate-cut trade; dead if
  BTC trades above $48,764.
- **Any other date:** long breakout — BTC breaks above $48,764 and runs to
  $50,000 on stops triggering above the overnight high; dead if BTC trades
  below $45,876.

Levels are anchored to the OKX BTC-USDT spot price observed at build time
(2026-12-08 ~08:08 CST): last $47,447.8, 24h range $45,876.5–$48,764.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Deterministic, standard library only, no network. Output is always two
sentences and well under the 400-character gate.

## License

MIT — see [LICENSE](LICENSE).
