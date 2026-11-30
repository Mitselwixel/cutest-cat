# Cutest Cat Picture Showdown

[![Bounty](https://make.fun/badge/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429)
[![Rank](https://make.fun/badge/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429/Mitselwixel/cutest-cat/rank.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429)
[![Reward](https://make.fun/badge/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429/Mitselwixel/cutest-cat/reward.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429)

Entry for the [Cutest Cat Picture Showdown](https://make.fun/bounty/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429) bounty on make.fun: one AI-generated picture of a cat, as endearing as possible.

## How it works

- `cat.jpg` — the entry image: an AI-generated cat picture, 1024x1024 JPEG, 195,350 bytes.
- `main.py` — Python 3.13, standard library only. It validates the gate (JPEG magic bytes `FFD8`, 1024x1024 dimensions parsed from the SOF marker — baseline SOF0 and progressive SOF2, zero dimensions rejected — at most 1 MiB) and then copies `cat.jpg` byte-for-byte to `/output/entry.png` with mode `0644`, verifying the copy by comparing sha256 afterwards. Any failed check exits non-zero with a clear message and a distinct exit code (2 not a JPEG, 3 wrong dimensions, 4 over the size limit, 5 verification failed). Input/output can be overridden with `--input` / `--output`. The copy is deterministic: running it twice produces identical output.
- `BUILD_LOG.md` — build log and local test results.
- `LICENSE` — MIT.

## Run

```sh
python3 main.py                                              # writes /output/entry.png
python3 main.py --input cat.jpg --output /tmp/out.png         # custom input/output
```
