# Stillborn Star

[![Name the Final Boss](https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d.svg)](https://make.fun/c/u-shino-name-the-final-boss-bba81f6d)
[![Rank](https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d/nonicon/StillbornStar/rank.svg)](https://make.fun/c/u-shino-name-the-final-boss-bba81f6d)
[![Reward](https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d/nonicon/StillbornStar/reward.svg)](https://make.fun/c/u-shino-name-the-final-boss-bba81f6d)

Entry for the make.fun bounty **Name the Final Boss**
(`u-shino-name-the-final-boss-bba81f6d`): one original name for a video
game's final boss, judged on how epic, memorable and fitting it sounds.

## The name

> **The Stillborn Star**

A star that was never born carries cosmic scale, tragic weight and
menace in three plain words. It sounds epic when spoken aloud, it is
easy to remember days later, and it hints at a final encounter against
something vast and dead — without explaining itself. It uses no
familiar fantasy or sci-fi name parts.

## How it works

`main.py` (Python 3 standard library only, no network access) writes
the name to `entry.txt` inside the output directory:

```sh
python3 main.py
```

The output directory defaults to `/output` and can be overridden with
the `OUTPUT_DIR` environment variable. The program cleans only the
contents of the output directory, never the directory itself.

## Verification

```sh
OUTPUT_DIR=/tmp/stillborn-out python3 -P -s main.py
cat /tmp/stillborn-out/entry.txt
```

Expected output: `The Stillborn Star` — 3 words, 18 characters.

## License

MIT — see [LICENSE](LICENSE).
