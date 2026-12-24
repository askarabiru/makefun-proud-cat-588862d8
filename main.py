"""Proud Cat, Obvious Crime Scene — wordless picture entry for make.fun.

A smug orange cat sits proudly beside an overturned flowerpot and a
spilled coffee cup. No words anywhere: the deadpan face tells it all.
Pure stdlib procedural PNG, 1024x1024.
"""

import math
import os
import struct
import zlib

W = H = 1024
px = bytearray(W * H * 3)


def set_px(x, y, color):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i + 3] = bytes(color)


def rect(x0, y0, x1, y1, color):
    for y in range(max(0, y0), min(H, y1)):
        for x in range(max(0, x0), min(W, x1)):
            set_px(x, y, color)


def ellipse(cx, cy, rx, ry, color):
    for y in range(int(cy - ry), int(cy + ry) + 1):
        t = (y - cy) / ry
        if abs(t) > 1:
            continue
        dx = rx * math.sqrt(1 - t * t)
        for x in range(int(cx - dx), int(cx + dx) + 1):
            set_px(x, y, color)


def circle(cx, cy, r, color):
    ellipse(cx, cy, r, r, color)


def polygon(points, color):
    ys = [p[1] for p in points]
    for y in range(min(ys), max(ys) + 1):
        nodes = []
        n = len(points)
        for i in range(n):
            x1, y1 = points[i]
            x2, y2 = points[(i + 1) % n]
            if (y1 <= y < y2) or (y2 <= y < y1):
                nodes.append(x1 + (y - y1) * (x2 - x1) / (y2 - y1))
        nodes.sort()
        for i in range(0, len(nodes) - 1, 2):
            for x in range(int(nodes[i]), int(nodes[i + 1]) + 1):
                set_px(x, y, color)


def line(x1, y1, x2, y2, width, color):
    steps = max(abs(x2 - x1), abs(y2 - y1), 1)
    for s in range(steps + 1):
        t = s / steps
        circle(int(x1 + (x2 - x1) * t), int(y1 + (y2 - y1) * t), width, color)


def arc(cx, cy, r, a0, a1, width, color):
    steps = 60
    for s in range(steps + 1):
        a = a0 + (a1 - a0) * s / steps
        circle(int(cx + r * math.cos(a)), int(cy + r * math.sin(a)), width, color)


# palette
WALL = (247, 232, 205)
WALL_D = (238, 218, 182)
FLOOR = (196, 141, 92)
FLOOR_D = (172, 118, 72)
RUG = (94, 156, 150)
RUG_D = (76, 132, 126)
ORANGE = (238, 150, 62)
ORANGE_D = (214, 118, 40)
CREAM = (255, 243, 220)
PINK = (240, 140, 150)
DARK = (52, 40, 34)
TERRA = (190, 96, 62)
TERRA_D = (160, 76, 48)
SOIL = (84, 58, 40)
LEAF = (86, 160, 92)
LEAF_D = (62, 128, 70)
COFFEE = (110, 72, 44)
CUP = (214, 64, 64)

# room: wall, baseboard, floor planks, rug
rect(0, 0, W, 650, WALL)
rect(0, 618, W, 650, WALL_D)
rect(0, 650, W, H, FLOOR)
for i, y in enumerate(range(690, H, 64)):
    rect(0, y, W, y + 5, FLOOR_D)
    rect((i * 317) % W, y - 60, (i * 317) % W + 5, y, FLOOR_D)
ellipse(512, 905, 430, 105, RUG_D)
ellipse(512, 898, 415, 96, RUG)

# crooked picture frame on the wall (collateral damage)
polygon([(120, 120), (330, 92), (352, 268), (142, 296)], (150, 104, 64))
polygon([(142, 140), (318, 116), (334, 252), (160, 276)], (214, 232, 238))
circle(258, 168, 26, (250, 205, 92))
polygon([(160, 276), (238, 196), (292, 238), (334, 252)], LEAF)

# spilled coffee cup, left, knocked clean onto its side
ellipse(252, 866, 168, 36, COFFEE)
ellipse(322, 882, 104, 22, (128, 86, 54))
polygon([(96, 764), (96, 856), (216, 842), (216, 778)], CUP)
ellipse(216, 810, 17, 34, (244, 244, 240))
ellipse(218, 810, 11, 25, COFFEE)
arc(96, 810, 34, 0.5 * math.pi, 1.5 * math.pi, 8, CUP)
line(228, 832, 292, 862, 7, COFFEE)
line(224, 796, 276, 842, 5, COFFEE)

# overturned flowerpot, right, soil everywhere
ellipse(792, 884, 190, 42, SOIL)
ellipse(720, 902, 120, 26, (104, 74, 50))
for sx, sy, sr in [(640, 866, 12), (700, 846, 9), (872, 850, 11), (920, 884, 13),
                   (668, 908, 8), (946, 842, 8), (606, 892, 7), (830, 922, 9)]:
    circle(sx, sy, sr, SOIL)
polygon([(852, 724), (852, 880), (706, 846), (706, 758)], TERRA)
polygon([(852, 724), (852, 880), (812, 872), (812, 732)], TERRA_D)
ellipse(852, 802, 20, 80, TERRA_D)
ellipse(854, 802, 13, 62, SOIL)
# plant sprawled out of the fallen pot, leaves on the floor
line(852, 802, 726, 792, 7, LEAF_D)
line(852, 802, 884, 806, 7, LEAF_D)
line(852, 802, 806, 822, 7, LEAF_D)
for lx, ly, lr, lc in [(712, 806, 34, LEAF), (668, 838, 26, LEAF_D),
                       (896, 820, 32, LEAF), (936, 852, 24, LEAF_D),
                       (806, 842, 28, LEAF), (760, 764, 22, LEAF_D),
                       (850, 762, 24, LEAF)]:
    ellipse(lx, ly, lr, lr * 0.55, lc)

# paw-print trail from the mess straight to the cat
for pxx, pyy in [(636, 872), (596, 896), (560, 868), (330, 884), (372, 906)]:
    ellipse(pxx, pyy, 15, 11, SOIL)
    for ox in (-16, 0, 16):
        circle(pxx + ox, pyy - 16, 6, SOIL)

# --- the cat: sitting tall, chest out, chin up, eyes serenely closed ---
# tail curled around the front
arc(470, 838, 168, 0.15 * math.pi, 0.95 * math.pi, 26, ORANGE)
arc(470, 838, 168, 0.15 * math.pi, 0.95 * math.pi, 10, ORANGE_D)
circle(622, 884, 30, ORANGE)
# body
ellipse(470, 716, 158, 178, ORANGE)
ellipse(470, 752, 96, 128, CREAM)
# haunches and front legs
ellipse(344, 830, 66, 58, ORANGE)
ellipse(596, 830, 66, 58, ORANGE)
rect(408, 742, 452, 884, ORANGE)
rect(488, 742, 532, 884, ORANGE)
ellipse(430, 890, 34, 17, CREAM)
ellipse(510, 890, 34, 17, CREAM)
for tx in (418, 430, 442, 498, 510, 522):
    line(tx, 880, tx, 894, 3, ORANGE_D)
# body stripes
for sx, sy in [(356, 668), (348, 716), (584, 668), (592, 716)]:
    arc(sx, sy, 30, -0.9, 0.9, 7, ORANGE_D)
# ears
polygon([(372, 428), (398, 300), (478, 392)], ORANGE)
polygon([(568, 428), (542, 300), (462, 392)], ORANGE)
polygon([(392, 404), (406, 338), (452, 392)], PINK)
polygon([(548, 404), (534, 338), (488, 392)], PINK)
# head held high
circle(470, 470, 138, ORANGE)
ellipse(470, 528, 82, 62, CREAM)
for sx in (428, 470, 512):
    line(sx, 344, sx, 386, 8, ORANGE_D)
# smug closed eyes: calm downward arcs
arc(404, 462, 34, 0.15 * math.pi, 0.85 * math.pi, 7, DARK)
arc(536, 462, 34, 0.15 * math.pi, 0.85 * math.pi, 7, DARK)
# raised, unbothered brows
arc(404, 428, 36, 1.15 * math.pi, 1.85 * math.pi, 5, ORANGE_D)
arc(536, 428, 36, 1.15 * math.pi, 1.85 * math.pi, 5, ORANGE_D)
# nose and the tiniest satisfied mouth
polygon([(452, 514), (488, 514), (470, 534)], PINK)
arc(448, 532, 22, 0.1 * math.pi, 0.9 * math.pi, 5, DARK)
arc(492, 532, 22, 0.1 * math.pi, 0.9 * math.pi, 5, DARK)
# whiskers, perfectly level
for wy, dy in [(512, -14), (528, 0), (544, 14)]:
    line(392, wy, 268, wy + dy, 4, (250, 250, 246))
    line(548, wy, 672, wy + dy, 4, (250, 250, 246))
# a single soil smudge on one cheek — evidence he will deny
circle(566, 540, 13, SOIL)
circle(584, 556, 8, SOIL)


def write_png(path):
    raw = b"".join(b"\x00" + bytes(px[y * W * 3:(y + 1) * W * 3]) for y in range(H))

    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(raw, 9))
           + chunk(b"IEND", b""))
    with open(path, "wb") as fh:
        fh.write(png)
    return len(png)


def main() -> None:
    targets = []
    out = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out and os.path.isdir(out):
        targets.append(os.path.join(out, "entry.png"))
    if os.path.isdir("/output"):
        targets.append("/output/entry.png")
    if not targets:
        targets.append("entry.png")
    for target in targets:
        size = write_png(target)
        print(f"wrote {target} ({size} bytes, {W}x{H})")


if __name__ == "__main__":
    main()
