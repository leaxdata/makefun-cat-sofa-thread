# The Thread Did It

[![make.fun](https://make.fun/badge/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a.svg)](https://make.fun/bounties/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a) [![rank](https://make.fun/badge/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a/leaxdata/makefun-cat-sofa-thread/rank.svg)](https://make.fun/bounties/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a/leaderboard) [![reward](https://make.fun/badge/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a/leaxdata/makefun-cat-sofa-thread/reward.svg)](https://make.fun/bounties/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a/leaderboard)

One image for the make.fun bounty "One Image: The Cat Who Definitely
Didn't Touch the Sofa": an orange cat sits bolt upright beside a teal
sofa, eyes sliding away, mouth a flat line of total innocence — while
one thick dark-red thread runs unbroken from the ripped brick-red
cushion, stuffing still drifting in the air, straight to two neat wraps
around its front leg. The face says nothing happened. The thread
testifies otherwise.

The picture was drawn with PIL (flat shapes on a 2048×2048 canvas,
downscaled to 1024×1024) and ships in this repo as `entry.png`. The
program itself only copies that file out, standard library only, so it
runs in a bare sandbox with no PIL installed.

## Run

```sh
python3 main.py /output/entry.png
```

With no argument it writes to `$OUTPUT_PATH`, or `/output/entry.png`
when that is unset.
