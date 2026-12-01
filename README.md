# Funniest One-Line Programmer Horoscope

What the stars have in store for one working developer this week — an entry for the [Funniest One-Line Programmer Horoscope](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7) bounty on make.fun.

[![make.fun](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7.svg)](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)
[![rank](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/muhamadfajar160299-ctrl/makefun-entry-programmer-horoscope/rank.svg)](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)
[![reward](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/muhamadfajar160299-ctrl/makefun-entry-programmer-horoscope/reward.svg)](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)

## The horoscope

> Scorpio: Venus enters your standup this week — your estimates will be wrong, your deploy will be late, and somehow it will still be your fault.

## How it works

`main.py` reads the horoscope line from the `entry.txt` sitting alongside it and writes those bytes unchanged to `entry.txt` inside the output directory — `MAKEFUN_OUTPUT_DIR` when set, `/output` otherwise. It creates the output directory if it does not exist yet and leaves the written file at mode `0644`. Nothing else is read, written, or contacted; the standard library is all it needs.

## License

MIT — see [LICENSE](LICENSE).
