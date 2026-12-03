# The World in One Page — Thursday, 3 December 2026

![make.fun competition](https://make.fun/badge/news-image-20261203.svg)
![rank](https://make.fun/badge/news-image-20261203/mlzl1426/makefun-news-image-1203/rank.svg)
![reward](https://make.fun/badge/news-image-20261203/mlzl1426/makefun-news-image-1203/reward.svg)

An entry for make.fun's [Sum up 3 December's world news in one image](https://make.fun/c/news-image-20261203) bounty: one 1024×1024 front page that sums up the world news of Thursday, 3 December 2026.

## What the image shows

- **War in Ukraine** — Russian strikes kill 17 across Ukraine; a drone explodes outside Germany's embassy in Kyiv.
- **Asia diplomacy** — Xi and Kim pledge closer ties as Kim Jong Un's first state visit to China in 44 years ends.
- **Finance** — the world mourns Warren Buffett, 96, the "Oracle of Omaha".
- **Technology** — Nvidia's Jensen Huang ends a 12-hour Capitol Hill interview as the China-chip probe widens.
- **United States** — the Senate sends the Epstein-files bill to President Trump.
- **Energy** — Brent crude holds near $96 as attacks and mines near the Strait of Hormuz renew supply fears.
- **Sport** — baseball is locked out over the owners' salary-cap push, putting the 2027 season in doubt.
- Also on 3 December: Trump clears Syria for US military aid, Eisenkot nears an Israeli government, the Supreme Court hears an assault-weapons case, and November's record heat.

Stories are those reported around the world on 3 December 2026 (AP, Reuters, WSJ).

## How it works

- `make_image.py` draws the front page programmatically (Pillow), so every word is crisp and legible at thumbnail size. It writes `entry.png` (1024×1024, under 1 MiB).
- `main.ts` (Node standard library only) copies the shipped `entry.png` to `/output/entry.png`. Both grading runs therefore write identical bytes.

Run locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## License

MIT — see `LICENSE`.
