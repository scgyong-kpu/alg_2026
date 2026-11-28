"""가장 먼 점을 다음 센터로 고르는 클러스터링 실습."""

from math import dist, inf
from random import randrange

import pyvisalgo as va


def farthest_point(nearest, centers):
    """센터로 선택하지 않은 점 중 최근접 거리가 가장 큰 점의 인덱스를 반환한다."""
    selected = set(centers)
    candidates = (index for index in range(len(nearest)) if index not in selected)
    return max(candidates, key=lambda index: nearest[index][0], default=None)


def add_center(points, centers, nearest, vis=None, start=None):
    """센터를 하나 고르고 각 점의 최근접 센터와 거리를 갱신한다."""
    if not points:
        return None

    if centers:
        center = farthest_point(nearest, centers)
    else:
        center = randrange(len(points)) if start is None else start
    if center is None:
        return None

    if vis:
        vis_previous_distance, previous_owner = nearest[center]
    centers.append(center)
    nearest[center] = (0, center)
    if vis:
        vis.begin_center(center, vis_previous_distance, previous_owner)
        if vis.stopped():
            return None

    for index, point in enumerate(points):
        if vis and vis.stopped():
            return None
        if index == center:
            continue
        distance = dist(point, points[center])
        previous_distance, previous_owner = nearest[index]
        vis_changed = False
        if distance < previous_distance:
            nearest[index] = (distance, center)
            vis_changed = True
        if vis:
            vis.compare(index, previous_distance, distance, vis_changed, previous_owner)
    return center


def group_points(centers, nearest):
    """센터 인덱스별로 소속 점의 인덱스를 모은다."""
    groups = {center: [] for center in centers}
    for index, (_, owner) in enumerate(nearest):
        groups[owner].append(index)
    return groups


if __name__ == "__main__":
    vis = va.visualizer("clustering")
    while va.running():
        data = va.next_data(__file__)
        centers = []
        nearest = [(inf, None)] * len(data.positions)  # 각 점의 (최근접 거리, 센터 인덱스)
        vis.setup(data, centers, nearest)
        while va.running():
            center = add_center(data.positions, centers, nearest, vis, getattr(data, "start", None))
            completed = center is not None and not vis.stopped()
            if not completed:
                vis.wait()
                break

            groups = group_points(centers, nearest)
            for owner, members in groups.items():
                names = ", ".join(data.vertices[index] for index in members)
                print(f"{data.vertices[owner]} · {len(members)}개: {names}")
            max_nearest_distance = max(distance for distance, _ in nearest)
            print(f"센터 {len(centers)}개 · 최대 최근접 거리 {max_nearest_distance:.2f}")
            vis_next_center = farthest_point(nearest, centers)
            vis.finish_center(vis_next_center, max_nearest_distance)
            if vis.wait() != "next_center":
                break
