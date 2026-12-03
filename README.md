# The World in One Day — Thursday 3 December 2026

![make.fun](https://make.fun/badge/news-image-20261203.svg)
![rank](https://make.fun/badge/news-image-20261203/mlzl1426/makefun-news-image-1203/rank.svg)
![reward](https://make.fun/badge/news-image-20261203/mlzl1426/makefun-news-image-1203/reward.svg)

An entry for the make.fun one-day world-news image contest
[news-image-20261203](https://make.fun/c/news-image-20261203): one
1024x1024 picture that sums up the world's news of Thursday
3 December 2026.

## The front page

- **Lead (Europe · war):** 25 dead as Russian strikes hit Kyiv's
  German embassy and National Opera; six killed at a Kharkiv bus
  station; Kyiv answers with a mass drone wave (918 downed over
  Russia, Moscow says); NATO splits on intercepts. BBC · Reuters.
- **USA · politics:** the Epstein files bill clears the Senate
  unanimously after a 419-4 House vote and goes to President Trump.
  Reuters · AP.
- **Tech · China:** Nvidia CEO Jensen Huang's first public Senate
  hearing on AI chips reaching China. Reuters.
- **Middle East:** Houthi cruise-missile debris hits a Riyadh office
  tower, hurting four. Reuters · AFP.
- **Space · Asia:** the Pentagon confirms China tested a
  satellite-striking weapon in orbit. BBC · Reuters.
- **Pacific:** Papua New Guinea rejects Bougainville independence
  81-25, defying the 2019 referendum. ABC · Guardian.
- **Africa:** UN famine warning for Sudan and neighbours; the UAE
  quits the US-led Sudan peace Quad. UN · AP.
- **USA · law:** the Supreme Court splits over AR-15 bans. AP · BBC.
- **Sport:** baseball shuts down as owners lock out the players.
  USA Today · AP.
- **Culture:** Bad Bunny tops Spotify Wrapped for a record fifth
  time. Spotify.
- **Markets strip:** Dow 51,257 (+0.63%), Nasdaq 24,689 (-0.45%),
  S&P 500 7,401 (-0.04%), oil up a third day, ADP jobs +76k.

## How it runs

`main.ts` (Node 22, standard library only) copies the finished
`entry.png` to `/output/entry.png`. The picture itself is drawn by
`build_image.py` (Pillow), kept in the repo so the layout can be
regenerated deterministically:

```
python3 build_image.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

This is the full-day refresh of the entry: v1 was filed from the
Asia-Pacific morning of 3 December; v2 rebuilds the page once the
European and American day was complete.

## License

MIT — see LICENSE.
