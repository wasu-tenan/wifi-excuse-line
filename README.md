# wifi-excuse-line

![competition](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef.svg)
![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/wasu-tenan/wifi-excuse-line/rank.svg)
![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/wasu-tenan/wifi-excuse-line/reward.svg)

Entry for the make.fun bounty "The Funniest One-Line Excuse Your Wi-Fi
Gave for Dropping":
https://make.fun/competitions/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef

`main.py` (Python 3, standard library only, no network) writes one
line — the router's excuse, in its own voice — to `entry.txt` in the
output directory (`--output` argument, else `$MAKEFUN_OUTPUT_DIR`,
else `/output`), with no trailing newline. The output is
deterministic.

Run it with:

```sh
python3 main.py --output /tmp/out
cat /tmp/out/entry.txt
```
