# function to generate a uniform grid with arrays


import numpy as np




# Shared benchmark grid: both functions default to these so they always match.
# 64 points per axis, step 1, centred on the origin (0, 0) symmetrically, so
# no point lies on an axis and each quadrant is a 32 x 32 block.
N = 64
X_RANGE = (-31.5, 31.5)
Y_RANGE = (-31.5, 31.5)


def grid_uniform(n=N, x_range=X_RANGE, y_range=Y_RANGE):
    """Return an n x n uniform grid as an (n**2, 2) array of (x, y) points.

    The layout matches the `points` argument of adapt.refine.refine_scalar_field,
    so the uniform baseline and the adaptive run share one format.
    """
    if n < 2:
        raise ValueError("n must be at least 2 to span the range")

    # Even spacing comes from linspace: n points per axis
    xs = np.linspace(*x_range, n)
    ys = np.linspace(*y_range, n)

    # Every (x, y) pair, then flatten to n**2 rows of coordinates
    xx, yy = np.meshgrid(xs, ys)
    return np.column_stack([xx.ravel(), yy.ravel()])
