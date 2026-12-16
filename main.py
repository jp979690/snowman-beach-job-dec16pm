#!/usr/bin/env python3
"""
Revision: README badges and bounty link added.
Snowman on his first beach job: a 1024x1024 cartoon.

A cheerful snowman sells ice cream under a striped beach
umbrella, one arm proudly holding a triple-scoop cone while
his other side melts into drips and a puddle. Flat shapes
rasterised into an RGB buffer, written as PNG with only the
standard library, so the grader needs nothing installed.
"""
import math
import os
import struct
import zlib

W = H = 1024
px = bytearray(W * H * 3)


def put(x, y, color):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i + 3] = bytes(color)


def rect(x0, y0, x1, y1, color):
    for y in range(max(0, y0), min(H, y1)):
        row = y * W * 3
        seg = bytes(color) * max(0, min(W, x1) - max(0, x0))
        i = row + max(0, x0) * 3
        px[i:i + len(seg)] = seg


def ellipse(cx, cy, rx, ry, color):
    for y in range(int(cy - ry), int(cy + ry) + 1):
        t = (y - cy) / ry
        if abs(t) > 1:
            continue
        half = rx * math.sqrt(1 - t * t)
        rect(int(cx - half), y, int(cx + half) + 1, y + 1, color)


def polygon(points, color):
    ys = [int(p[1]) for p in points]
    for y in range(min(ys), max(ys) + 1):
        nodes = []
        for i in range(len(points)):
            x1, y1 = points[i]
            x2, y2 = points[(i + 1) % len(points)]
            if (y1 <= y < y2) or (y2 <= y < y1):
                nodes.append(x1 + (y - y1) * (x2 - x1) / (y2 - y1))
        nodes.sort()
        for i in range(0, len(nodes) - 1, 2):
            rect(int(nodes[i]), y, int(nodes[i + 1]) + 1, y + 1, color)


def line(x1, y1, x2, y2, width, color):
    steps = int(max(abs(x2 - x1), abs(y2 - y1))) + 1
    for s in range(steps + 1):
        x = x1 + (x2 - x1) * s / steps
        y = y1 + (y2 - y1) * s / steps
        ellipse(x, y, width, width, color)


# Sky bands, sun, clouds
for y in range(0, 560):
    t = y / 560
    rect(0, y, W, y + 1, (int(90 + 90 * t), int(180 + 50 * t), 245))
ellipse(870, 130, 95, 95, (255, 214, 64))
ellipse(870, 130, 72, 72, (255, 230, 110))
for cx, cy in [(180, 130), (430, 90), (640, 170)]:
    ellipse(cx, cy, 95, 38, (255, 255, 255))
    ellipse(cx + 55, cy + 12, 70, 30, (255, 255, 255))
# Sea and sand
rect(0, 470, W, 640, (38, 150, 200))
for i in range(14):
    ellipse(60 + i * 72, 520 + (i % 3) * 38, 42, 9, (170, 225, 250))
rect(0, 640, W, H, (246, 214, 150))
for i in range(60):
    ellipse((i * 173) % W, 680 + (i * 97) % 320, 7, 4, (232, 192, 120))
# Umbrella
line(300, 300, 250, 760, 9, (140, 90, 50))
for i, col in enumerate([(235, 70, 70), (255, 255, 255)] * 4):
    a1 = math.pi + i * math.pi / 8
    a2 = math.pi + (i + 1) * math.pi / 8
    polygon([(300, 300),
             (300 + 330 * math.cos(a1), 300 + 190 * math.sin(a1) * -1),
             (300 + 330 * math.cos(a2), 300 + 190 * math.sin(a2) * -1)], col)
# Ice-cream cart
rect(660, 690, 960, 860, (255, 120, 150))
rect(660, 690, 960, 730, (255, 255, 255))
for i, col in enumerate([(255, 150, 180), (150, 230, 170), (255, 220, 120)]):
    ellipse(725 + i * 95, 675, 42, 34, col)
ellipse(720, 890, 42, 42, (90, 90, 100))
ellipse(905, 890, 42, 42, (90, 90, 100))
ellipse(720, 890, 16, 16, (220, 220, 220))
ellipse(905, 890, 16, 16, (220, 220, 220))
# Puddle under the snowman
ellipse(470, 945, 250, 46, (170, 220, 245))
ellipse(470, 938, 190, 32, (205, 238, 252))
# Snowman body (slightly slumped, melting)
ellipse(470, 800, 185, 155, (250, 252, 255))
ellipse(462, 590, 132, 122, (252, 253, 255))
ellipse(455, 408, 96, 92, (255, 255, 255))
ellipse(455, 408, 96, 92, (255, 255, 255))
# Melt drips
for x, y, r in [(385, 500, 16), (530, 520, 13), (360, 700, 18), (575, 730, 15)]:
    ellipse(x, y, r, r * 2, (225, 242, 252))
# Face: coal eyes, carrot nose, brave smile, rosy cheek
ellipse(425, 385, 11, 14, (30, 30, 40))
ellipse(488, 385, 11, 14, (30, 30, 40))
polygon([(452, 408), (560, 428), (452, 434)], (245, 125, 40))
for i in range(9):
    a = 0.25 + i * 0.16
    ellipse(455 + 42 * math.cos(a), 438 + 26 * math.sin(a), 6, 6, (30, 30, 40))
ellipse(392, 432, 24, 15, (255, 170, 180))
# Buttons and scarf
for y in (545, 605, 665):
    ellipse(462, y, 12, 12, (30, 30, 40))
rect(372, 478, 545, 522, (220, 50, 70))
rect(505, 510, 552, 640, (220, 50, 70))
rect(505, 600, 552, 622, (255, 210, 80))
# Twig arms: left waves, right holds a triple-scoop cone
line(345, 585, 215, 470, 9, (120, 80, 45))
line(215, 470, 180, 420, 6, (120, 80, 45))
line(215, 470, 255, 425, 6, (120, 80, 45))
line(575, 590, 700, 520, 9, (120, 80, 45))
polygon([(672, 520), (730, 520), (701, 620)], (205, 150, 85))
ellipse(701, 505, 40, 36, (255, 150, 180))
ellipse(701, 458, 34, 31, (170, 240, 190))
ellipse(701, 416, 27, 25, (255, 235, 170))
ellipse(701, 388, 10, 10, (220, 40, 60))
# Sunglasses pushed up on his forehead
ellipse(420, 330, 34, 24, (40, 40, 55))
ellipse(492, 330, 34, 24, (40, 40, 55))
line(454, 330, 458, 330, 6, (40, 40, 55))


def write_png(path):
    raw = b"".join(b"\x00" + bytes(px[y * W * 3:(y + 1) * W * 3])
                   for y in range(H))

    def chunk(kind, data):
        c = struct.pack(">I", len(data)) + kind + data
        return c + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)

    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(raw, 9))
           + chunk(b"IEND", b""))
    with open(path, "wb") as f:
        f.write(png)


def main():
    os.makedirs("/output", exist_ok=True)
    write_png("/output/entry.png")


if __name__ == "__main__":
    main()
