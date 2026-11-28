"""가장 먼 점을 다음 센터로 고르는 클러스터링 실습."""

from math import inf
from random import randrange

import pyvisalgo as va


def farthest_point(distances, centers):
    """센터로 선택하지 않은 점 중 최근접 거리가 가장 큰 점의 인덱스를 반환한다."""
    pass


def add_center(points, centers, nearest, distances, vis=None, start=None):
    """시작 점이 지정되면 그 점을, 없으면 무작위 점을 첫 센터로 고른다."""
    if not points or centers:
        return None

    center = randrange(len(points)) if start is None else start
    centers.append(center)
    if vis:
        vis.begin_center(center, inf, None)
    return center


if __name__ == "__main__":
    vis = va.visualizer("clustering")
    while va.running():
        data = va.next_data(__file__)
        centers = []
        nearest = [None] * len(data.positions)
        distances = [inf] * len(data.positions)
        vis.setup(data, centers, nearest, distances)
        add_center(data.positions, centers, nearest, distances, vis, getattr(data, "start", None))
        vis.wait()
