"""가장 먼 점을 다음 센터로 고르는 클러스터링 실습."""

from math import dist, inf
from random import randrange

import pyvisalgo as va


def farthest_point(distances, centers):
    """센터로 선택하지 않은 점 중 최근접 거리가 가장 큰 점의 인덱스를 반환한다."""
    selected = set(centers)
    candidates = (index for index in range(len(distances)) if index not in selected)
    return max(candidates, key=lambda index: distances[index], default=None)


def add_center(points, centers, nearest, distances, vis=None, start=None):
    """첫 센터를 고르거나 기존 센터에서 가장 먼 점을 다음 센터로 고른다."""
    if not points:
        return None

    if centers:
        center = farthest_point(distances, centers)
    else:
        center = randrange(len(points)) if start is None else start
    if center is None:
        return None

    previous_distance = distances[center]
    previous_owner = nearest[center]
    centers.append(center)
    nearest[center] = center
    distances[center] = 0
    if vis:
        vis.begin_center(center, previous_distance, previous_owner)
    if len(centers) > 1:  # 이번 단계에서는 두 번째 센터를 고른 뒤 나머지 점의 거리 갱신은 미룬다.
        return center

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
            vis.finish_center(farthest_point(distances, centers), max(distances))
        if vis.wait() == "next_center":
            center = add_center(data.positions, centers, nearest, distances, vis)
            if center is not None and not vis.stopped():
                vis.msg_action("두 번째 센터를 골랐다. 나머지 점의 최근접 센터는 아직 갱신하지 않았다.")
            vis.wait()
