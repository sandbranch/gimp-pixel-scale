#!/usr/bin/env python3
"""Print the header demo of index.html: a small heart, nearest 2x and Scale2x.

Scale2x is applied with the rules published at https://www.scale2x.it/algorithm
(edges repeat the nearest pixel). Each pixel becomes a <i> with a colour class;
the page's CSS lays them out in a grid.
"""

HEART = [
    ".kk...kk.",
    "krrk.kwrk",
    "krrrkrwrk",
    "krrrrrrrk",
    ".krrrrrk.",
    "..krrrk..",
    "...krk...",
    "....k....",
]


def px(img, x, y):
    h, w = len(img), len(img[0])
    return img[min(max(y, 0), h - 1)][min(max(x, 0), w - 1)]


def scale2x(img):
    out = []
    for y in range(len(img)):
        top, bot = [], []
        for x in range(len(img[0])):
            B, D, E = px(img, x, y - 1), px(img, x - 1, y), px(img, x, y)
            F, H = px(img, x + 1, y), px(img, x, y + 1)
            if B != H and D != F:
                e0 = D if D == B else E
                e1 = F if B == F else E
                e2 = D if D == H else E
                e3 = F if H == F else E
            else:
                e0 = e1 = e2 = e3 = E
            top += [e0, e1]
            bot += [e2, e3]
        out += ["".join(top), "".join(bot)]
    return out


def nearest2x(img):
    out = []
    for row in img:
        r = "".join(c * 2 for c in row)
        out += [r, r]
    return out


def html(img, name):
    cells = "".join("<i class=%s></i>" % ("o" if c == "." else c)
                    for row in img for c in row)
    return ('<div class="px %s" style="--w:%d" aria-hidden="true">%s</div>'
            % (name, len(img[0]), cells))


if __name__ == "__main__":
    print(html(HEART, "orig"))
    print(html(nearest2x(HEART), "nn"))
    print(html(scale2x(HEART), "s2x"))
