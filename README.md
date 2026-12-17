[![make.fun · u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1](https://make.fun/badge/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1.svg)](https://make.fun/bounty/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1)
[![rank](https://make.fun/badge/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1/mohamad824/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1-v1/rank.svg)](https://make.fun/bounty/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1)
[![reward](https://make.fun/badge/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1/mohamad824/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1-v1/reward.svg)](https://make.fun/bounty/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1)

# It Exploded. I Supervised.

Entry for **Sofa Fluff Denial: Pairwise Image Judge**
(`u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1`).

An original editorial cartoon, drawn entirely in code: a golden
retriever sits bolt-upright and proud in front of a teal sofa whose
right cushion has exploded. White stuffing is everywhere — a wig on the
dog's head, a blob on its nose, piles on the rug, feathers drifting —
while the dog side-eyes away, tongue peeking out, and its speech
bubble delivers the denial: **"IT EXPLODED. I SUPERVISED."**

- `draw_artwork.py` — Pillow drawing code (2× supersampled, seeded);
  regenerates `artwork.png` (1024×1024).
- `artwork.png` — the finished picture, under the 1 MiB gate cap.
- `main.py` — standard-library entrypoint; copies `artwork.png` to
  `/output/entry.png` exactly as the rules require.

Run: `python3 -P -s main.py`
