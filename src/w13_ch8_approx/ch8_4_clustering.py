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
    """센터를 하나 고르고 각 점의 최근접 센터와 거리를 갱신한다."""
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
        if vis.stopped():
            return None

    for index, point in enumerate(points):
        if vis and vis.stopped():
            return None
        if index == center:
            continue
        distance = dist(point, points[center])
        previous_distance = distances[index]
        previous_owner = nearest[index]
        changed = distance < previous_distance
        if changed:
            nearest[index] = center  # 거리와 함께 가장 가까운 센터의 인덱스를 기록한다.
            distances[index] = distance
        if vis:
            vis.compare(index, previous_distance, distance, changed, previous_owner)
    return center


if __name__ == "__main__":
    vis = va.visualizer("clustering")
    while va.running():
        data = va.next_data(__file__)
        centers = []
        nearest = [None] * len(data.positions)
        distances = [inf] * len(data.positions)
        vis.setup(data, centers, nearest, distances)
        while va.running():
            center = add_center(data.positions, centers, nearest, distances, vis, getattr(data, "start", None))
            if center is not None and not vis.stopped():
                radius = max(distances)
                print(f"센터 {len(centers)}개 · 최대 최근접 거리 {radius:.2f}")
                vis.finish_center(farthest_point(distances, centers), radius)
            if vis.wait() != "next_center":
                break
