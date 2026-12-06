# control algorithm: corner-first sweep over the uniform benchmark grid

import numpy as np

from uniform_grid import N, X_RANGE, Y_RANGE


def shell_sweep(n=N, x_range=X_RANGE, y_range=Y_RANGE):
    """Control sweep: return one (2t+1, 2) batch of (x, y) points per tick t.

    Uses the same n x n grid as grid_uniform(n, x_range, y_range) and always
    starts at its upper-left corner (min x, max y), moving right (+x) and
    down (-y). Each diagonal point is reached at tick t and launches two
    walkers: one along its row (right), one down its column. All walkers
    advance one step per tick, so tick t visits exactly the L-shaped layer of
    points whose larger offset from the corner is t.

    With the defaults (64x64 from -31.5 to 31.5, step 1):
        tick 0: (-31.5, 31.5)
        tick 1: (-30.5, 30.5) diagonal, (-30.5, 31.5) row walker,
                (-31.5, 30.5) column walker
        ...
        tick 63: the final layer, ending at (31.5, -31.5)
    """
    if n < 2:
        raise ValueError("n must be at least 2 to span the range")

    # Same coordinates as grid_uniform; y runs top to bottom from the corner
    xs = np.linspace(*x_range, n)
    ys = np.linspace(*y_range, n)
    return control_algorithm(xs, ys)


def control_algorithm(xs, ys):
    """Same sweep over arbitrary (e.g. non-uniform) gridlines.

    xs ascending left to right, ys ascending bottom to top; the sweep starts at
    (xs[0], ys[-1]) and moves right and down.
    """
    xs = np.asarray(xs)
    ys = np.asarray(ys)[::-1]
    n = len(xs)
    if len(ys) != n:
        raise ValueError("xs and ys must have the same length")
    batches = []
    for t in range(n):
        # Grid offsets (i, j): i steps right, j steps down from the corner
        offsets = [(t, t)]                  # diagonal walker
        for d in range(t):                  # walkers launched at diagonal d
            offsets.append((t, d))          # row walker, now t steps right
            offsets.append((d, t))          # column walker, now t steps down
        batch = np.array([(xs[i], ys[j]) for i, j in offsets])
        batches.append(batch)
    return batches
