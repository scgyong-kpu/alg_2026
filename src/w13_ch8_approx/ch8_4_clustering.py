"""가장 먼 점을 다음 센터로 고르는 클러스터링 실습."""

from math import inf

import pyvisalgo as va


def farthest_point(distances, centers):
    """센터로 선택하지 않은 점 중 최근접 거리가 가장 큰 점의 인덱스를 반환한다."""
    pass


def add_center(points, centers, nearest, distances, vis=None, start=None):
    """센터를 하나 선택하고 각 점의 최근접 센터와 거리를 갱신한다."""
    pass


if __name__ == "__main__":
    vis = va.visualizer("clustering")
    while va.running():
        data = va.next_data(__file__)
        centers = []
        nearest = [None] * len(data.positions)
        distances = [inf] * len(data.positions)
        vis.setup(data, centers, nearest, distances)
        vis.wait()
