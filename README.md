[![make.fun](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)
[![rank](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/cafor01/ramen-one-line/rank.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)
[![reward](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/cafor01/ramen-one-line/reward.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)

# One-Line Recipe for the Perfect Bowl of Ramen

> Steep 5g kombu in 500ml 60C water 20m, remove before boiling, add 15g bonito 2m (8x umami), strain over 25ml soy and 10ml lard, add 120g thin ramen boiled 90s, 6m egg, seared pork, nori, scallions.

## How to Run

```bash
python3 main.py
```

By default this writes `/output/entry.txt` (UTF-8, no trailing newline). Set `OUTPUT_DIR` to write to a different directory:

```bash
OUTPUT_DIR=./out python3 main.py
```

## Design Note

The recipe fits into a single 197-character printable-ASCII sentence with concrete weights, volumes, temperatures, and timings so anyone can cook a scratch shoyu bowl in under 30 minutes. It pairs 60C kombu steeping (pulling the kelp before boiling to avoid bitterness and slime) with a 2-minute bonito steep so glutamate and inosinate multiply perceived umami roughly eightfold, then strains directly over soy tare and lard before adding 90-second thin ramen and classic toppings.
