"""가장 먼 점을 다음 센터로 고르는 클러스터링 실습."""

from math import dist, inf
from random import randrange

import pyvisalgo as va


def farthest_point(distances, centers):
    """센터로 선택하지 않은 점 중 최근접 거리가 가장 큰 점의 인덱스를 반환한다."""
    pass


def add_center(points, centers, nearest, distances, vis=None, start=None):
    """첫 센터를 고르고 모든 점에서 그 센터까지의 거리를 기록한다."""
    if not points or centers:
        return None

    center = randrange(len(points)) if start is None else start
    centers.append(center)
    nearest[center] = center
    distances[center] = 0
    if vis:
        vis.begin_center(center, inf, None)

    for index, point in enumerate(points):
        if vis and vis.stopped():
            return None
        if index == center:
            continue
        distance = dist(point, points[center])
        nearest[index] = center  # 거리와 함께 가장 가까운 센터의 인덱스를 기록한다.
        distances[index] = distance
        if vis:
            vis.compare(index, inf, distance, True, None)
    return center


if __name__ == "__main__":
    vis = va.visualizer("clustering")
    while va.running():
        data = va.next_data(__file__)
        centers = []
        nearest = [None] * len(data.positions)
        distances = [inf] * len(data.positions)
        vis.setup(data, centers, nearest, distances)
        center = add_center(data.positions, centers, nearest, distances, vis, getattr(data, "start", None))
        if center is not None and not vis.stopped():
            vis.msg_action(f"모든 점에서 첫 센터까지의 거리를 기록했다. 최대 거리 {max(distances):.2f}")
        vis.wait()
