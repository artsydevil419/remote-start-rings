"""Make phone-friendly PNGs (one per shape) from heart-and-star.svg.

Black shape on white (white hole), cropped tight, 40 pixels per mm.
"""
import re
import cv2
import numpy as np

PX = 40  # pixels per mm
svg = open("heart-and-star.svg").read()
for name, d in re.findall(r'id="(\w+)"[^>]* d="([^"]+)"', svg):
    rings = [np.array(re.findall(r"(-?[\d.]+),(-?[\d.]+)", s), float)
             for s in d.split("Z") if s.strip()]
    outer, hole = rings
    x0, y0 = outer.min(0)
    w, h = outer.max(0) - outer.min(0)
    W, H = int(round(w * PX)) + 1, int(round(h * PX)) + 1
    mask = np.zeros((H, W), np.uint8)
    pts = lambda r: ((r - [x0, y0]) * PX * 16).round().astype(np.int32).reshape(-1, 1, 2)
    cv2.fillPoly(mask, [pts(outer)], 255, cv2.LINE_AA, shift=4)
    cv2.fillPoly(mask, [pts(hole)], 0, cv2.LINE_AA, shift=4)
    pad = 2 * PX  # 2 mm white margin so the edge isn't clipped
    img = np.full((H + 2 * pad, W + 2 * pad), 255, np.uint8)
    img[pad:pad + H, pad:pad + W] = 255 - mask
    cv2.imwrite(f"{name}.png", img)
    print(f"{name}.png  {w:.1f} x {h:.1f} mm = {w/25.4:.2f} x {h/25.4:.2f} in")
