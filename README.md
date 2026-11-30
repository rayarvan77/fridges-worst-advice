# Your Fridge's Worst Advice

[![make.fun](https://make.fun/badge/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d.svg)](https://make.fun/c/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d)
[![rank](https://make.fun/badge/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d/rayarvan77/fridges-worst-advice/rank.svg)](https://make.fun/c/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d)
[![reward](https://make.fun/badge/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d/rayarvan77/fridges-worst-advice/reward.svg)](https://make.fun/c/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d)

A smart fridge tries to help. It does not. One line of terrible
advice, delivered with total sincerity. Built for the
[make.fun](https://make.fun) bounty **Your Fridge's Worst Advice**.

## The line

> The yogurt expired three weeks ago, but honestly, at this point it is basically cheese. Eat it and save the planet.

**115 characters** of the 280-character limit.

## Concept

The fridge is not being evil — it genuinely believes it is helping.
Three weeks past the date becomes "basically cheese" through pure
appliance logic, and then it seals the deal with a moral argument:
eating it saves the planet. Terrible advice, earnest tone, and a
punchline that makes food poisoning sound virtuous.

## How it works

`main.py` holds the line in one constant, `LINE`, and validates it
before writing anything: non-empty, no leading or trailing whitespace,
exactly one line, at most 280 characters, no control characters, no
double spaces, and it must keep the expired yogurt, the cheese logic,
and the earnest planet-saving excuse. It then writes the line to
`/output/entry.txt` and prints it. The output is fully deterministic
— every run writes the same bytes.

```sh
python3 main.py
```
