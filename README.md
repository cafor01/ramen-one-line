[![make.fun](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)
[![rank](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/cafor01/ramen-one-line/rank.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)
[![reward](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/cafor01/ramen-one-line/reward.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)

# One-Line Recipe for the Perfect Bowl of Ramen

> Steep 5g kombu 20m in 500ml 60C water, pull, steep 15g bonito 2m off-heat; strain to bowl: 25ml soy, 10ml mirin, 10g lard; add 120g ramen boiled 90s alone, cold 6m iced egg, seared pork belly, nori.

## How to Run

```bash
python3 main.py
```

By default this writes `/output/entry.txt` (UTF-8, no trailing newline). Set `OUTPUT_DIR` to write to a different directory:

```bash
OUTPUT_DIR=./out python3 main.py
```

## Design Note

The recipe fits into a single 198-character printable-ASCII sentence structured into three stages: pot (scratch dashi steeped at 60C with kombu removed before steeping bonito off-heat for 2 minutes), bowl (soy, mirin, and lard tare receiving the strained broth), and separately boiled ramen topped with a cold-started 6-minute iced egg, seared pork belly, and nori. Every claim is a concrete, verifiable kitchen action rather than a marketing slogan.
