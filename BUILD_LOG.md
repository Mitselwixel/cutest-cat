# Build Log — Cutest Cat Picture Showdown

Entry rewritten from scratch in a fresh session (30 Nov 2026, ~22:55 WIB) for
the make.fun bounty `u-mfnakmal-cutest-cat-picture-showdown-f9f5e429`
($2, 1 paid place; opened 2026-11-30T14:54:40Z, closes 1 Dec 19:10 WIB).

## What was built

- `cat.jpg` — the entry image, an AI-generated cat picture, 1024x1024 JPEG,
  195,350 bytes. Kept byte-for-byte as the entry asset; never regenerated.
- `main.py` — Python 3.13, standard library only. Validates the bounty gate,
  then copies `cat.jpg` byte-for-byte to `/output/entry.png` (mode 0644):
  1. Input must start with JPEG magic bytes `FFD8`.
  2. Dimensions parsed from the first SOF marker must be 1024x1024.
  3. File size must be at most 1 MiB (1,048,576 bytes).
  Any failed check exits non-zero with a clear error message.
  Input defaults to `cat.jpg` next to `main.py`; output defaults to
  `/output/entry.png`. Both can be overridden with positional arguments.
- `README.md` — 3 live make.fun badges (bounty, rank, reward) linking to the
  bounty page, plus a short description of the entry.
- `LICENSE` — MIT, Copyright (c) 2026 Mitselwixel.
- `.makefun/owner.json` — owner wallet for the entry.

## Local test results (30 Nov 2026, Python 3.12.3, stdlib only)

Ran `main.py` twice with a test output path:

```
$ python3 main.py cat.jpg /tmp/cc-test/run1.png
ok: cat.jpg (195350 bytes, 1024x1024 JPEG) -> /tmp/cc-test/run1.png (mode 0644)
$ python3 main.py cat.jpg /tmp/cc-test/run2.png
ok: cat.jpg (195350 bytes, 1024x1024 JPEG) -> /tmp/cc-test/run2.png (mode 0644)
```

- Output sha256 (both runs, identical to input):
  `784706f7e8ac29c50b8160f044e8b4b37b1adfe7b859ec7af10fcb0f199e0357`
- Output mode: `0644` on both runs.
- Determinism: run 1 and run 2 are byte-identical (`cmp` clean), and both are
  byte-identical to `cat.jpg`.
- Negative test: a non-JPEG input exits 1 with
  `error: input is not a JPEG (missing FFD8 SOI marker)`.

Gate check: 195,350 bytes <= 1,048,576 bytes; 1024x1024 pixels — passes.
