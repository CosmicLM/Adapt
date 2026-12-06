"""Plot the non-uniform grid from non_uniform_grid.py.

usage: python tests/plot_nonuniform_grid.py [--out results/nonuniform_grid.png] [--no-show]

Left: the whole grid as one set of black gridlines. Each row and column is a
line through its points, joined across the whole grid; points with no
neighbour in their row (the half-step points on the left edge) get short
ticks. Right: a zoom on the upper-left corner (-7, 7), where the half y-step
column and the double x-step rows meet.
"""
import argparse
import os
import sys

import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from non_uniform_grid import N, EDGE, BAND_ROWS, base_step, grid_non_uniform


def gridline_segments(points, hx):
    """Segments joining neighbouring points along each row and column.

    Each segment is ((x0, y0), (x1, y1)). A point with no neighbour in its row
    gets a short horizontal tick so it stays visible.
    """
    segs = []
    for axis in (1, 0):                       # rows share y, columns share x
        key = np.round(points[:, axis], 9)
        for v in np.unique(key):
            line = points[key == v]
            line = line[np.argsort(line[:, 1 - axis])]
            if len(line) == 1:
                if axis == 1:                 # lone point in a row: draw a tick
                    x, y = line[0]
                    segs.append(((x - 0.3 * hx, y), (x + 0.3 * hx, y)))
                continue
            segs.extend((tuple(a), tuple(b)) for a, b in zip(line[:-1], line[1:]))
    return np.array(segs)


def draw(ax, points, hx, lw):
    ax.add_collection(LineCollection(gridline_segments(points, hx), colors="black", lw=lw))
    ax.set_aspect("equal")
    ax.set_xlabel("x")
    ax.set_ylabel("y")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=os.path.join(os.path.dirname(__file__), "..",
                                                  "results", "nonuniform_grid.png"))
    ap.add_argument("--no-show", action="store_true")
    a = ap.parse_args()

    points = grid_non_uniform()
    hx = hy = base_step(N, EDGE)

    fig, (full, zoom) = plt.subplots(1, 2, figsize=(15, 8),
                                     gridspec_kw={"width_ratios": [1.2, 1]})
    draw(full, points, hx, lw=0.5)
    full.set_xlim(-EDGE - 0.3, EDGE + 0.3)
    full.set_ylim(-EDGE - 0.3, EDGE + 0.3)
    full.set_title(f"Non-uniform grid: {len(points)} points, "
                   f"({-EDGE}, {EDGE}) to ({EDGE}, {-EDGE})")

    # Zoom on the upper-left corner, tall enough to show where the double
    # x-step rows end
    zx, zy = 10, BAND_ROWS + 4
    x0, y1 = -EDGE, EDGE
    draw(zoom, points, hx, lw=1.2)
    zoom.set_xlim(x0 - 0.5 * hx, x0 + (zx + 0.5) * hx)
    zoom.set_ylim(y1 - (zy + 0.5) * hy, y1 + 0.5 * hy)
    zoom.set_title(f"Zoom on corner ({x0}, {y1})", fontsize=10)
    full.add_patch(plt.Rectangle((x0 - 0.5 * hx, y1 - (zy + 0.5) * hy), (zx + 1) * hx, (zy + 1) * hy,
                                 fill=False, ec="#d62728", lw=1.2))

    fig.tight_layout()
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    fig.savefig(a.out, dpi=150, bbox_inches="tight")
    print("saved", os.path.abspath(a.out))
    if not a.no_show:
        plt.show()


if __name__ == "__main__":
    main()
