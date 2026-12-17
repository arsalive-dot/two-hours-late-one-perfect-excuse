# Two Hours Late, One Perfect Excuse

[![make.fun bounty](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![rank](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/arsalive-dot/two-hours-late-one-perfect-excuse/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3#leaderboard)
[![reward](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/arsalive-dot/two-hours-late-one-perfect-excuse/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3#leaderboard)

An entry for the [Two Hours Late, One Perfect Excuse](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3) bounty on [make.fun](https://make.fun): one believable but ridiculous text to the boss after oversleeping by two hours, in 25 words or fewer.

## The text

> Sorry, boss, just woke up. Accidentally set my alarm for 7:00pm, dreamed I was already presenting, then woke up hugging my laptop like a pillow!

144 characters, 25 words. The PM-alarm mistake, the dream of already being at work, and the laptop-as-pillow payoff.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` is standard-library only. It writes the entry text to `/output/entry.txt` atomically (temporary file, then `os.replace`) with mode `644`, and asserts the gate limits (1–180 characters, at most 25 words) before writing.

## License

MIT — see [LICENSE](LICENSE).
