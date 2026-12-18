# Save the Burnt Rice

[![Save the Burnt Rice](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea.svg)](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea)
[![Rank](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/Luis-00004/burnt-rice-20261218/rank.svg)](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea)
[![Reward](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/Luis-00004/burnt-rice-20261218/reward.svg)](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea)

A three-step kitchen rescue for the top layer of scorched rice, in 275 characters.

## Entry

> 1. Off heat, don't stir: spoon clean top rice onto a cold plate, leaving a pale buffer over the crust. 2. Spread thin, uncovered, 2 minutes so smoky steam escapes, not rains back. 3. Rest halved onion cut-side down on it 5 minutes to absorb burnt smell; remove, fluff, serve.

## Why it works

- **Don't stir, leave a buffer:** the burnt flavour is concentrated in the crust. Stirring mixes scorched grains through the whole pot; spooning only the clean top layer — and deliberately leaving a pale buffer layer over the crust — keeps the rescued rice uncontaminated.
- **Cold plate:** moving the rice off the heat and onto a cold surface stops residual cooking, so the grains don't keep absorbing smoke from below.
- **Spread thin, uncovered:** a thin, uncovered layer vents the smoky steam outward. Covered or piled rice traps that steam, which condenses and rains the burnt taste back onto the grains.
- **Halved onion, cut-side down:** the onion acts as an absorbent deodoriser, pulling the remaining burnt smell out of the rice during its five-minute rest. Remove it, fluff, and serve — no onion flavour left behind.

## Run

```bash
python3 main.py            # writes the entry to /output/entry.txt
python3 main.py entry.txt  # or to a path you choose
```

Standard library only, deterministic output. `main.py` self-checks that the entry is 1–280 characters with exactly three numbered steps before writing.
