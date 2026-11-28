"""Minimum enclosing circles for the clustering display."""

from itertools import combinations
from math import dist, isclose
from random import Random


def _inside(point, circle):
    x, y, radius = circle
    distance = dist(point, (x, y))
    return distance <= radius or isclose(distance, radius, rel_tol=1e-12, abs_tol=1e-12)


def _diameter(a, b):
    return (a[0] + b[0]) / 2, (a[1] + b[1]) / 2, dist(a, b) / 2


def _boundary_circle(boundary):
    if not boundary:
        return 0, 0, 0
    if len(boundary) == 1:
        return *boundary[0], 0

    for a, b in combinations(boundary, 2):
        circle = _diameter(a, b)
        if all(_inside(point, circle) for point in boundary):
            return circle

    a, b, c = boundary
    bx, by = b[0] - a[0], b[1] - a[1]
    cx, cy = c[0] - a[0], c[1] - a[1]
    cross = bx * cy - by * cx
    if cross == 0:
        return _diameter(*max(combinations(boundary, 2), key=lambda pair: dist(*pair)))
    b_squared = bx * bx + by * by
    c_squared = cx * cx + cy * cy
    x = a[0] + (cy * b_squared - by * c_squared) / (2 * cross)
    y = a[1] + (bx * c_squared - cx * b_squared) / (2 * cross)
    return x, y, dist(a, (x, y))


def _welzl(points, boundary, count):
    if count == 0 or len(boundary) == 3:
        return _boundary_circle(boundary)
    point = points[count - 1]
    circle = _welzl(points, boundary, count - 1)
    if _inside(point, circle):
        return circle
    return _welzl(points, (*boundary, point), count - 1)


def welzl(points):
    """Return (x, y, radius) in input coordinates."""
    shuffled = list(points)
    Random(0).shuffle(shuffled)
    return _welzl(shuffled, (), len(shuffled))
