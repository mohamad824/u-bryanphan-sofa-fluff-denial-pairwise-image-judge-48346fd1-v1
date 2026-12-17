#!/usr/bin/env python3
"""Original editorial cartoon drawn with Pillow at 2x, downscaled to 1024.

Scene: a golden retriever sits bolt-upright and smug in front of a teal
sofa whose right cushion has exploded. White stuffing is everywhere --
a wig on the dog's head, a blob on its nose, piles on the rug -- while
the dog looks away and claims it merely supervised the explosion.
"""
import math, random
from PIL import Image, ImageDraw, ImageFont

S = 2
W = 1024 * S
img = Image.new("RGB", (W, W), (255, 243, 214))
d = ImageDraw.Draw(img, "RGBA")
INK = (74, 44, 28)
GOLD = (232, 164, 74); GOLD_D = (196, 122, 44); GOLD_L = (250, 205, 130)
CREAM = (255, 238, 205); TEAL = (24, 138, 140); TEAL_D = (15, 102, 108)
TEAL_L = (64, 175, 172); CORAL = (240, 106, 84); WHITE = (255, 255, 250)
random.seed(48346)

def X(v): return v * S
def box(a, b, c, e): return [X(a), X(b), X(c), X(e)]
def ell(a, b, c, e, fill, outline=None, w=0):
    d.ellipse(box(a, b, c, e), fill=fill, outline=outline, width=X(w) if w else 1)
def rrect(a, b, c, e, r, fill, outline=None, w=0):
    d.rounded_rectangle(box(a, b, c, e), radius=X(r), fill=fill,
                        outline=outline, width=X(w) if w else 1)
def poly(pts, fill, outline=None, w=0):
    p = [(X(x), X(y)) for x, y in pts]
    d.polygon(p, fill=fill)
    if outline: d.line(p + [p[0]], fill=outline, width=X(w), joint="curve")
def line(pts, fill, w=4):
    d.line([(X(x), X(y)) for x, y in pts], fill=fill, width=X(w), joint="curve")
def arc(a, b, c, e, s, t, fill, w=5):
    d.arc(box(a, b, c, e), s, t, fill=fill, width=X(w))
def font(size):
    return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", X(size))

# --- room: sunburst wall, floor, rug ---
for i in range(24):
    a1 = i * math.pi / 12; a2 = a1 + math.pi / 24
    poly([(512, 430),
          (512 + 900 * math.cos(a1), 430 + 900 * math.sin(a1)),
          (512 + 900 * math.cos(a2), 430 + 900 * math.sin(a2))],
         (255, 236, 190) if i % 2 else (255, 246, 222))
d.rectangle(box(0, 800, 1024, 1024), fill=(238, 196, 150))
for x in range(-100, 1100, 130):
    line([(x, 1024), (x + 90, 800)], (222, 172, 122), 4)
ell(60, 790, 964, 990, (248, 178, 150), INK, 4)
ell(120, 822, 904, 962, (252, 199, 168))
for i in range(28):  # rug dashes
    x = 150 + i * 27
    line([(x, 940), (x + 14, 940)], CORAL, 4)

# --- framed picture, knocked crooked (evidence of chaos) ---
cx, cy, ang = 150, 150, -0.16
def rot(x, y):
    return (cx + x * math.cos(ang) - y * math.sin(ang),
            cy + x * math.sin(ang) + y * math.cos(ang))
poly([rot(-95, -75), rot(95, -75), rot(95, 75), rot(-95, 75)], (146, 96, 58), INK, 4)
poly([rot(-78, -58), rot(78, -58), rot(78, 58), rot(-78, 58)], (190, 226, 238))
ell(*[v for p in [rot(-30, -35), rot(35, 30)] for v in p], (255, 214, 92))
line([rot(-78, 58), rot(-20, 5), rot(25, 40), rot(60, 0), rot(78, 58)], (90, 160, 110), 10)

# --- sofa ---
rrect(96, 330, 928, 640, 55, TEAL, INK, 6)                 # backrest
for x in (300, 512, 724):
    line([(x, 345), (x, 625)], TEAL_D, 5)                  # back seams
rrect(120, 560, 500, 790, 38, TEAL_L, INK, 6)              # intact left cushion
rrect(150, 585, 470, 760, 30, None, TEAL_D, 4)
rrect(524, 560, 904, 790, 38, TEAL_L, INK, 6)              # exploded right cushion
# torn hole with jagged fabric flaps
hole = [(640, 610), (700, 585), (745, 625), (810, 600), (845, 660),
        (805, 700), (840, 745), (760, 760), (720, 720), (655, 755),
        (625, 700), (665, 660)]
poly(hole, (38, 58, 62), INK, 5)
for pts in [[(640, 610), (585, 565), (665, 655)],
            [(845, 660), (905, 620), (810, 700)],
            [(720, 720), (700, 800), (770, 755)]]:
    poly(pts, TEAL_D, INK, 4)
rrect(52, 470, 190, 830, 55, TEAL, INK, 6)                 # arms
rrect(834, 470, 972, 830, 55, TEAL, INK, 6)
ell(70, 478, 172, 565, TEAL_L, INK, 4); ell(852, 478, 954, 565, TEAL_L, INK, 4)
rrect(96, 760, 928, 845, 25, TEAL_D, INK, 6)               # base
for x in (150, 850):
    poly([(x, 845), (x + 42, 845), (x + 34, 895), (x + 8, 895)], (120, 76, 44), INK, 4)

def fluff(cx, cy, r, n=7):
    """A puffy stuffing cloud: overlapping white lobes, soft grey shade."""
    for i in range(n):
        a = i * 2 * math.pi / n
        lx, ly = cx + r * .55 * math.cos(a), cy + r * .42 * math.sin(a)
        ell(lx - r * .55, ly - r * .45, lx + r * .55, ly + r * .45, WHITE)
    ell(cx - r * .8, cy - r * .62, cx + r * .8, cy + r * .62, WHITE)
    arc(cx - r * .45, cy - r * .3, cx + r * .1, cy + r * .35, 20, 160, (205, 216, 222), 3)
    arc(cx + r * .05, cy - r * .45, cx + r * .6, cy + r * .2, 200, 330, (205, 216, 222), 3)

# stuffing erupting from the hole, behind the dog -- kept high and to the
# right so the dark torn hole itself stays readable at a glance
for cx, cy, r in [(770, 565, 78), (855, 625, 58), (700, 600, 52)]:
    fluff(cx, cy, r)
poly(hole, (38, 58, 62), INK, 5)  # redraw hole over the eruption base
for pts in [[(640, 610), (575, 560), (670, 660)],          # torn fabric flaps
            [(845, 660), (910, 615), (805, 705)],
            [(720, 725), (695, 805), (775, 758)]]:
    poly(pts, TEAL_D, INK, 4)
fluff(745, 640, 46); fluff(680, 700, 36, 6)
# a ripped-off cushion chunk on the rug, stuffing spilling out
poly([(150, 800), (300, 770), (345, 845), (210, 885), (140, 855)], TEAL_L, INK, 5)
poly([(205, 805), (275, 795), (300, 840), (225, 855)], (38, 58, 62), INK, 4)
fluff(255, 825, 42, 6)

# --- tail, sweeping out with a fluff pompom on the tip ---
line([(600, 830), (720, 875), (820, 845)], GOLD_D, 46)
line([(600, 830), (720, 875), (820, 845)], GOLD, 34)
for i in range(5):
    line([(760 + i * 14, 838 + i * 4), (800 + i * 12, 872)], GOLD_D, 4)

# --- dog body, sitting proudly upright ---
ell(330, 820, 520, 945, GOLD, INK, 6)                      # haunches
ell(505, 820, 695, 945, GOLD, INK, 6)
poly([(392, 520), (632, 520), (672, 880), (352, 880)], GOLD, INK, 6)
ell(425, 560, 600, 885, CREAM)                             # chest
for i in range(6):                                         # chest fur zigzag
    y = 610 + i * 42
    line([(452, y), (512, y + 26), (572, y)], (240, 205, 150), 5)
# front legs ramrod straight, paws planted like a statue
for x in (428, 548):
    rrect(x, 680, x + 52, 905, 24, GOLD, INK, 5)
    ell(x - 12, 878, x + 68, 930, GOLD_L, INK, 5)
    for t in (-18, 4, 26):
        line([(x + 28 + t, 892), (x + 28 + t, 916)], INK, 4)
for x in (345, 600):                                       # hind paws splayed
    ell(x, 895, x + 110, 950, GOLD_L, INK, 5)
    for t in (28, 55, 82):
        line([(x + t, 910), (x + t, 936)], INK, 4)
# red collar with a star tag: a dog with nothing to hide
arc(408, 500, 616, 640, 15, 165, CORAL, 26)
arc(408, 500, 616, 640, 15, 165, INK, 3)
star = []
for i in range(10):
    a = -math.pi / 2 + i * math.pi / 5; rr = 30 if i % 2 == 0 else 13
    star.append((512 + rr * math.cos(a), 618 + rr * math.sin(a)))
poly(star, (255, 205, 64), INK, 4)

# --- head: chin up, ears flopped, eyes sliding away ---
ell(318, 250, 452, 540, GOLD_D, INK, 6)                    # ears
ell(572, 250, 706, 540, GOLD_D, INK, 6)
for x0 in (350, 605):
    for i in range(4):
        line([(x0 + i * 16, 320), (x0 + i * 13, 480)], (168, 98, 36), 5)
ell(352, 205, 672, 565, GOLD, INK, 7)                      # skull
ell(392, 235, 632, 420, GOLD_L)                            # forehead light
ell(408, 385, 616, 565, CREAM, INK, 5)                     # muzzle
ell(462, 398, 562, 468, (52, 36, 34), None)                # nose
ell(482, 408, 522, 432, (140, 110, 105))                   # nose shine
line([(512, 466), (512, 505)], INK, 6)
arc(448, 470, 512, 540, 20, 130, INK, 6)                   # smug half-smile
arc(512, 470, 580, 535, 35, 140, INK, 6)
ell(545, 505, 580, 545, (244, 130, 140), INK, 3)           # tongue tip peeking
# side-eye: pupils parked far left, brows raised in innocence
for cx in (442, 582):
    ell(cx - 42, 300, cx + 42, 372, WHITE, INK, 5)
    ell(cx - 40, 316, cx - 2, 360, (52, 36, 34))
    ell(cx - 32, 322, cx - 18, 338, WHITE)
    arc(cx - 48, 264, cx + 48, 330, 200, 335, INK, 8)      # raised brow
for cx in (398, 626):                                      # blush
    ell(cx - 34, 405, cx + 34, 448, (248, 170, 140, 160))

# --- fluff evidence ON the dog ---
fluff(512, 205, 78)                                        # stuffing wig
fluff(430, 232, 48); fluff(598, 228, 50)
fluff(560, 415, 30, 6)                                     # blob on the nose
fluff(455, 905, 42, 6); fluff(640, 900, 38, 6)             # on the paws
fluff(838, 838, 46, 6)                                     # tail pompom

# --- fluff everywhere else: floor piles, drifting puffs, feathers ---
for cx, cy, r in [(180, 880, 66), (275, 925, 52), (760, 930, 60),
                  (885, 905, 48), (120, 760, 44), (905, 745, 42)]:
    fluff(cx, cy, r)
for _ in range(46):
    x, y = random.uniform(40, 984), random.uniform(90, 880)
    if 330 < x < 700 and 180 < y < 620: continue
    r = random.uniform(9, 26)
    ell(x - r, y - r * .7, x + r, y + r * .7, (255, 255, 250, 225))
for _ in range(14):                                        # soft drifting feathers
    x, y = random.uniform(60, 960), random.uniform(120, 820)
    if 340 < x < 690 and 190 < y < 600: continue
    a = random.uniform(0, 6.28); ca, sa = math.cos(a), math.sin(a)
    pts = []
    for t in range(13):                                    # rounded leaf outline
        u = t / 12 * 2 - 1
        v = 9 * math.sin(math.pi * (u + 1) / 2)
        pts.append((x + 24 * u * ca - v * sa, y + 24 * u * sa + v * ca))
    for t in range(12, -1, -1):
        u = t / 12 * 2 - 1
        v = -9 * math.sin(math.pi * (u + 1) / 2)
        pts.append((x + 24 * u * ca - v * sa, y + 24 * u * sa + v * ca))
    poly(pts, WHITE, (200, 210, 218), 2)
    line([(x - 20 * ca, y - 20 * sa), (x + 20 * ca, y + 20 * sa)], (200, 210, 218), 2)

# --- speech bubble: the denial ---
rrect(578, 42, 992, 196, 42, WHITE, INK, 6)
poly([(700, 190), (640, 262), (782, 192)], WHITE)
line([(700, 190), (640, 262)], INK, 6); line([(640, 262), (782, 192)], INK, 6)
for txt, y, size, col in [("IT EXPLODED.", 68, 43, INK),
                          ("I SUPERVISED.", 124, 43, CORAL)]:
    tw = d.textlength(txt, font=font(size))
    d.text((X(785) - tw / 2, X(y)), txt, font=font(size), fill=col)

img = img.resize((1024, 1024), Image.LANCZOS)
img.save("artwork.png", optimize=True)
print("artwork.png written")
