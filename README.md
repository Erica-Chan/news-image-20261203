# news-image-20261203

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/Erica-Chan/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/Erica-Chan/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

One image summing up the world's news of **Thursday 3 December 2026**: 33 stories from 8 regions on a single broadsheet page. Three big leads — Kim Jong Un's first state visit to China and his meeting with Xi Jinping, Russian strikes on Kyiv that killed at least 8 and damaged the UK ambassador's residence and the German embassy, and a UN report finding reasonable grounds that Israel committed war crimes in Lebanon — plus ten illustrated mid stories, a UTC timeline, a numbers strip, twenty more stories in brief, and a world map with numbered pins.

## Run it

```sh
python3 compose_poster.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`compose_poster.py` reads `stories.json` and draws `entry.png` (1024×1024, deterministic — two runs produce identical bytes) with Pillow and the Liberation fonts. `main.ts` copies the shipped `entry.png` to the output directory; `validate_poster.py` checks the local gate (size, dimensions, determinism, story counts).

---

<sub>Entered on [make.fun](https://make.fun/?ref=96p1ekwa&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>
