"""Make heart and star tactile frames for a 1" x 1/2" button.

Writes heart-and-star.svg: each shape is one piece with a rectangular
hole that fits around the button. Needs shapely (pip install shapely).
"""
import math
from shapely.geometry import Polygon, box
from shapely import affinity

BW, BH = 25.4, 12.7      # button width and height, mm
CLEAR = 1.0              # gap around the button, mm
BAND = 4.5               # minimum frame thickness, mm
hw, hh = BW/2 + CLEAR, BH/2 + CLEAR
hole = box(-hw, -hh, hw, hh)
need = box(-hw, -hh, hw, hh).buffer(BAND)


def heart():
    pts = []
    for i in range(400):
        t = 2*math.pi*i/400
        pts.append((16*math.sin(t)**3,
                    -(13*math.cos(t) - 5*math.cos(2*t) - 2*math.cos(3*t) - math.cos(4*t))))
    return Polygon(pts)


def star(ratio=0.55):
    pts = []
    for i in range(10):
        a = -math.pi/2 + i*math.pi/5
        r = 1 if i % 2 == 0 else ratio
        pts.append((r*math.cos(a), r*math.sin(a)))
    return Polygon(pts).buffer(0.04, join_style=1)   # slightly rounded tips


def fit(shape):
    """Smallest scale (sliding the shape up/down) that still holds the band."""
    best = None
    for dy in [x/100 for x in range(-40, 41)]:
        s = affinity.translate(shape, 0, dy*shape.bounds[3])
        lo, hi = 0.1, 200
        for _ in range(60):
            m = (lo+hi)/2
            if affinity.scale(s, m, m, origin=(0, 0)).contains(need):
                hi = m
            else:
                lo = m
        if best is None or hi < best[0]:
            best = (hi, s)
    return affinity.scale(best[1], best[0], best[0], origin=(0, 0))


def path(poly):
    return "M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in list(poly.exterior.coords)[:-1]) + " Z"


shapes = [("heart", fit(heart())), ("star", fit(star()))]
x, gap, H, out = 8, 8, 0, []
for name, s in shapes:
    minx, miny, maxx, maxy = s.bounds
    print(name, f"{maxx-minx:.1f} x {maxy-miny:.1f} mm")
    H = max(H, maxy-miny)
for name, s in shapes:
    minx, miny, maxx, maxy = s.bounds
    dx, dy = x - minx, gap - miny
    o, h = affinity.translate(s, dx, dy), affinity.translate(hole, dx, dy)
    out.append(f'<path id="{name}" fill="#000" fill-rule="evenodd" d="{path(o)} {path(h)}"/>')
    x += maxx - minx + gap
W, H = x, H + 2*gap
with open("heart-and-star.svg", "w") as f:
    f.write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W:.1f}mm" height="{H:.1f}mm" '
            f'viewBox="0 0 {W:.2f} {H:.2f}">\n' + "\n".join(out) + "\n</svg>\n")
print("sheet", f"{W:.1f} x {H:.1f} mm")
