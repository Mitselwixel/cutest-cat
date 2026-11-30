# BUILD_LOG — Cutest Cat Picture Showdown

Bounty: `u-mfnakmal-cutest-cat-picture-showdown-f9f5e429` — "Cutest Cat Picture Showdown", $2, 1st place only.
Opened: 2026-11-30T14:54:40Z (21:54:40 WIB). Deadline: 2026-12-01T12:10:00Z (19:10 WIB).
Built: 30 Nov 2026 ~22:25 WIB, after opening, in one session.

## Kit
Fresh kit downloaded 30 Nov 22:22 WIB, sha256 verified against the
`x-kit-tarball-sha256` header: f751889f54e585b467b3215aeef4d520678847ef86684800966f3b15def03147.
Kit dir: `~/workspace/make-fun/work/kit-cutest-cat/`.

## The picture
- AI-generated with the image tool: tiny fluffy orange tabby kitten, mid-yawn,
  wedged into a small cardboard box, big amber eyes, warm golden-hour light.
- Source render 1600x1600 PNG (2,509,948 bytes) archived at
  `~/workspace/make-fun/work/cutest-cat-source-1600.png`.
- Shipped as `cat.jpg`: resized to 1024x1024, JPEG quality 92, 195,350 bytes.
  Gate: at most 1 MiB and 1024x1024 — passes with room to spare; the small
  size also wins the tie-break (smaller file wins an exact rate tie).
- No text in the image (kept clean; the cat carries the cuteness).

## The program
`main.py` (Python 3.13, stdlib only, no network): validates the gate
(JPEG magic + SOF dimensions + size cap), then copies `cat.jpg` unchanged
to `/output/entry.png` (mode 0644). Deterministic: verified byte-identical
across two local runs.

## Judge strategy
The judge weighs, in order: cat as the whole point; cuteness at a glance;
a small story (mid-yawn + wedged in a box are the brief's own examples);
craft in light/colour; a fresh angle. This entry answers all five.
