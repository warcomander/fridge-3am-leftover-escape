# fridge-3am-leftover-escape

[![make.fun](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/warcomander/fridge-3am-leftover-escape/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/warcomander/fridge-3am-leftover-escape/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)

## The Great Leftover Escape

3 A.M. exactly, and the leftovers are breaking out. The spaghetti has
pried open its own container on the top shelf and braided itself into
the rope; below, a meatball holds the flashlight and a broccoli lookout
keeps the rope steady. No caption needed: dinner is escaping before it
can be reheated.

One image, one jailbreak -- told entirely by the food, using the one
thing only spaghetti could bring to a prison break.

## How it works

- `source.webp` — the original square scene.
- `build_entry.py` — deterministic Pillow build: resize-only (the rope
  runs the full height; cropping would cut the escapee or the lookouts),
  adaptive 256-colour palette PNG under the 1 MiB cap. Writes `entry.png`.
- `main.ts` — Node standard library only. Copies `entry.png` into
  `$MAKEFUN_OUTPUT_DIR` (or `/output`), failing loudly if the file
  is missing, empty, or over 1 MiB.

## Rebuild

```sh
python3 build_entry.py
MAKEFUN_OUTPUT_DIR=/tmp/out node main.ts
```
