"""가장 먼 점을 다음 센터로 고르는 클러스터링 실습."""

from math import dist, inf
from random import randrange

from heapdict import heapdict

import pyvisalgo as va


def add_center(points, centers, nearest, vis=None, start=None):
    """센터를 하나 고르고 각 점의 최근접 센터와 거리를 갱신한다."""
    if not points:
        return None

    first_center = not centers
    if first_center:
        center = randrange(len(points)) if start is None else start
        if vis:
            # 첫 센터를 고르기 전에는 거리와 소속이 미정임을 화면에 알린다.
            vis_previous_distance, previous_owner = inf, None
    else:
        if not nearest:
            return None
        # 가장 먼 점을 꺼내 센터로 확정하면 그 점은 후보 힙에서 빠진다.
        center, (negative_distance, previous_owner) = nearest.popitem()
        vis_previous_distance = -negative_distance

    centers.append(center)
    if vis:
        vis.begin_center(center, vis_previous_distance, previous_owner)
        if vis.stopped():
            return None

    selected = set(centers)
    for index, point in enumerate(points):
        if vis and vis.stopped():
            return None
        if index in selected:
            continue
        distance = dist(point, points[center])
        vis_changed = False
        if first_center:
            nearest[index] = (-distance, center)
            if vis:
                # 첫 거리 기록을 보여줄 때만 이전 값으로 inf와 None을 넘긴다.
                vis_previous_distance, previous_owner = inf, None
                vis_changed = True
        else:
            negative_distance, previous_owner = nearest[index]
            previous_distance = -negative_distance
            if distance < previous_distance:
                nearest[index] = (-distance, center)
                vis_changed = True
            vis_previous_distance = previous_distance
        if vis:
            vis.compare(index, vis_previous_distance, distance, vis_changed, previous_owner)
    return center


if __name__ == "__main__":
    vis = va.visualizer("clustering")
    while va.running():
        data = va.next_data(__file__)
        centers = []
        # 키는 점의 인덱스, 값은 (-최근접 거리, 소속 센터의 인덱스)이다.
        # 거리에 음수를 붙이면 최소 힙에서 가장 먼 점을 먼저 꺼낼 수 있다.
        # 거리가 같으면 그중 어느 점을 골라도 된다. 점의 인덱스는
        # popitem()이 키로 반환하므로 값에 다시 저장할 필요가 없다.
        nearest = heapdict()
        vis.setup(data, centers, nearest)
        while va.running():
            center = add_center(data.positions, centers, nearest, vis, getattr(data, "start", None))
            if center is not None and not vis.stopped():
                if nearest:
                    vis_next_center, (negative_distance, _) = nearest.peekitem()
                    max_nearest_distance = -negative_distance
                else:
                    vis_next_center, max_nearest_distance = None, 0
                print(f"센터 {len(centers)}개 · 최대 최근접 거리 {max_nearest_distance:.2f}")
                vis.finish_center(vis_next_center, max_nearest_distance)
            if vis.wait() != "next_center":
                break
