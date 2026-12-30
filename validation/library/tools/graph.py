"""Turn pixel positions on a scanned graph into numbers, and draw them back for checking.

A panel is described by the pixel position of its four corners and the values at those
corners. A perspective transform between the two corrects for a tilted or stretched scan.
Needs numpy; the overlay also needs Pillow.
"""
import numpy as np


class Panel:
    def __init__(self, bl, br, tl, tr, x, y):
        """bl..tr: pixel (x, y) of the corners. x=(left, right), y=(bottom, top) values."""
        self.px = np.array([bl, br, tl, tr], float)
        self.val = np.array([(x[0], y[0]), (x[1], y[0]), (x[0], y[1]), (x[1], y[1])], float)
        self.h = self._homography(self.px, self.val)
        self.hinv = np.linalg.inv(self.h)

    @staticmethod
    def _homography(a, b):
        rows, rhs = [], []
        for (x, y), (u, v) in zip(a, b):
            rows.append([x, y, 1, 0, 0, 0, -u * x, -u * y]); rhs.append(u)
            rows.append([0, 0, 0, x, y, 1, -v * x, -v * y]); rhs.append(v)
        h = np.linalg.solve(np.array(rows), np.array(rhs))
        return np.append(h, 1).reshape(3, 3)

    @staticmethod
    def _apply(h, x, y):
        p = h @ np.array([x, y, 1.0])
        return float(p[0] / p[2]), float(p[1] / p[2])

    def value(self, px, py):
        return self._apply(self.h, px, py)

    def pixel(self, x, y):
        return self._apply(self.hinv, x, y)


def overlay(image, items, out, zoom=2, box=None):
    """items: list of (px, py, colour). Draws an open cross round each position."""
    from PIL import Image, ImageDraw
    im = Image.open(image).convert("RGB")
    x0, y0 = 0, 0
    if box:
        im = im.crop(box); x0, y0 = box[:2]
    im = im.resize((im.width * zoom, im.height * zoom), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    for px, py, col in items:
        x, y = (px - x0) * zoom, (py - y0) * zoom
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            d.line([x + dx * 9 * zoom, y + dy * 9 * zoom, x + dx * 4 * zoom, y + dy * 4 * zoom], fill=col, width=2)
        d.point((x, y), fill=col)
    im.save(out)
