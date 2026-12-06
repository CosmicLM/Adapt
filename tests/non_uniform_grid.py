# function to generate the non-uniform benchmark grid with arrays
#
# One grid over [-7, 7] x [-7, 7], built on a base step h = 14/63 (the 64-line
# symmetric layout of uniform_grid.py: lines at +-h/2, +-3h/2, ..., +-7, none
# on an axis). Its parts:
#
#   upper half (y > 0)   uniform rows and columns on the base step, except:
#     top-left band      the top third of the rows (11 of 32), left of x = 0,
#                        use double the x-step
#     left edge column   the column at x = -7 uses half the y-step
#   lower half (y < 0)   graded on both axes: gaps grow steadily from half the
#                        base step at the bottom corners (-7, -7) and (7, -7)
#                        to about double it next to x = 0 and y = 0; the right
#                        side mirrors the left
#   x-axis row (y = 0)   one shared row holding every column position from
#                        both halves, so each column meets it, aligned or not
#
# No randomness: the rules fix every point.

import numpy as np

N = 64                     # base lines per axis
EDGE = 7.0                 # grid spans -EDGE .. EDGE on both axes (square cells)
BAND_ROWS = round((N // 2) / 3)   # top third of the upper half's 32 rows -> 11
BAND_X_FACTOR = 2          # band rows: double the base x-step
EDGE_COL_Y_FACTOR = 0.5    # left edge column: half the base y-step
GRADE_FIRST = 0.5          # lower half: first gap at the outer edge, x h
GRADE_LAST = 2.0           # lower half: second-to-last gap, next to an axis, x h


def base_step(n=N, edge=EDGE):
    """Base step for n symmetric lines from -edge to edge."""
    if n < 4 or n % 2:
        raise ValueError("n must be even and at least 4")
    return 2 * edge / (n - 1)


def graded_lines(outer, inner, h, first=GRADE_FIRST, last=GRADE_LAST):
    """Lines from the outer edge to the inner edge with linearly growing gaps.

    The first gap is exactly first*h. Each later gap grows by the same amount,
    sized so the gaps fill the span exactly. The number of gaps is the one that
    brings the second-to-last gap closest to last*h (a whole number of lines
    can't always hit it exactly).
    """
    span = abs(inner - outer)
    a = first * h
    best = None
    for k in range(3, int(span / a) + 1):
        d = (span - k * a) / (k * (k - 1) / 2)   # growth per gap
        err = abs(a + (k - 2) * d - last * h)
        if d >= 0 and (best is None or err < best[0]):
            best = (err, k, d)
    _, k, d = best
    gaps = a + d * np.arange(k)
    lines = outer + np.sign(inner - outer) * np.concatenate([[0], np.cumsum(gaps)])
    lines[-1] = inner                            # remove rounding drift
    return lines


def _mesh(xs, ys):
    xx, yy = np.meshgrid(xs, ys)
    return np.column_stack([xx.ravel(), yy.ravel()])


def grid_non_uniform(n=N, edge=EDGE):
    """Return the non-uniform grid as a (k, 2) array of (x, y) points.

    Same layout as grid_uniform, so it can be passed straight to
    adapt.refine.refine_scalar_field. With the defaults it has 3263 points.
    """
    h = base_step(n, edge)
    m = n // 2
    lines = np.linspace(-edge, edge, n)
    left_x, right_x = lines[:m], lines[m:]       # -7 .. -h/2 and h/2 .. 7
    upper_y = lines[m:][::-1]                    # 7 down to h/2

    parts = []

    # Upper half, right of x = 0: uniform
    parts.append(_mesh(right_x, upper_y))
    # Upper half, left of x = 0, below the band and right of the edge column: uniform
    parts.append(_mesh(left_x[1:], upper_y[BAND_ROWS:]))
    # Top-left band: double x-step, from the left edge toward x = 0
    band_x = np.arange(-edge, -h / 2 + 1e-12, BAND_X_FACTOR * h)
    parts.append(_mesh(band_x, upper_y[:BAND_ROWS]))
    # Left edge column: half y-step, from the top edge down to y = h/2
    step = EDGE_COL_Y_FACTOR * h
    col_y = edge - step * np.arange(int(round((edge - h / 2) / step)) + 1)
    parts.append(np.column_stack([np.full_like(col_y, -edge), col_y]))

    # Lower half: graded on both axes, right side mirrors the left
    graded = graded_lines(-edge, -h / 2, h)      # -7 .. -h/2, fine at -7
    lower_x = np.concatenate([graded, -graded[::-1]])
    parts.append(_mesh(lower_x, graded))

    # Shared x-axis row: every column position from both halves
    axis_x = np.unique(np.round(np.concatenate([lines, lower_x]), 9))
    parts.append(np.column_stack([axis_x, np.zeros_like(axis_x)]))

    # The band and the edge column share their crossing points: keep one each
    points = np.vstack(parts)
    _, keep = np.unique(np.round(points, 9), axis=0, return_index=True)
    return points[np.sort(keep)]
