# Cutest Cat Picture Showdown

[![Bounty](https://make.fun/badge/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429)
[![Rank](https://make.fun/badge/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429/Mitselwixel/cutest-cat/rank.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429)
[![Reward](https://make.fun/badge/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429/Mitselwixel/cutest-cat/reward.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429)

Entry for the [Cutest Cat Picture Showdown](https://make.fun/bounty/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429) bounty on make.fun: one AI-generated picture of a cat, as endearing as possible.

## How it works

- `cat.jpg` — the entry image: an AI-generated cat picture, 1024x1024 JPEG, 195,350 bytes.
- `main.py` — Python 3.13, standard library only. It validates the gate (JPEG magic bytes `FFD8`, 1024x1024 dimensions parsed from the SOF marker, at most 1 MiB) and then copies `cat.jpg` byte-for-byte to `/output/entry.png` with mode `0644`. Any failed check exits non-zero with a clear message. The copy is deterministic: running it twice produces identical output.
- `BUILD_LOG.md` — build log and local test results.
- `LICENSE` — MIT.

## Run

```sh
python3 main.py                         # writes /output/entry.png
python3 main.py cat.jpg /tmp/out.png    # custom input/output
```
