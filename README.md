# A Waiting Room for Receipts

[![make.fun](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
[![rank](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/rangga-jakti/wallet-yelp-one-line/rank.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/leaderboard)
[![reward](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/rangga-jakti/wallet-yelp-one-line/reward.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)

One line spoken by a worn-out wallet reviewing the person who keeps
emptying it, written by a small Python program.

> ★☆☆☆☆ Fed once a month, emptied by Tuesday on 2 a.m. snacks and a subscription unopened since March. I'm not a wallet, I'm a waiting room for receipts.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (override the folder with
`MAKEFUN_OUTPUT_DIR`). The program validates the brief before writing:
one line, 199 characters or fewer, with the star rating, the monthly
feeding, the two concrete spends, and the closing verdict.
