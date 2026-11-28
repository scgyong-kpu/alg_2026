"""Draw the farthest-first center choices and nearest-center assignments."""

from colorsys import hsv_to_rgb
from math import inf
from types import SimpleNamespace

import pygame

from ..core import colors
from .plane import PlaneVisualizer
from .welzl import welzl


class ClusteringVisualizer(PlaneVisualizer):
    explanation_hidden = False
    show_links = True
    show_circles = True

    def setup(self, data, centers, nearest):
        self.points = [SimpleNamespace(x=x, y=y) for x, y in data.positions]
        self.names = data.vertices
        self.centers = centers
        self.nearest = nearest
        self.nearest_is_list = isinstance(nearest, list)
        self.center_colors = {}
        self.cluster_members = {}
        self.cluster_circles = {}
        self.dirty_circles = set()
        self.animated_circles = {}
        self.active_center = None
        self.active_point = None
        self.previous_owner = None
        self.link_progress = 1.0
        self.next_center = None
        self.max_nearest_distance = None
        self.set_data_info(data)
        self.msg_action("첫 센터를 고른다.")
        self._fit_map()

    def _fit_map(self):
        self.plane_rect = (55, 103, 1490, 737 if self.explanation_hidden else 688)
        self.fit_button = (1501, 111, 32, 32)
        if self.points:
            self.fit_plane(self.points)

    def begin_center(self, index, distance, previous_owner):
        self.active_center = index
        self.active_point = None
        self.previous_owner = None
        self.next_center = None
        hue = (0.57 + (len(self.centers) - 1) * 0.61803398875) % 1
        self.center_colors[index] = tuple(round(value * 255) for value in hsv_to_rgb(hue, 0.55, 0.95))
        self.cluster_members[index] = set()
        self._move_point(index, previous_owner)
        name = self.names[index]
        if distance == inf:
            self.msg_action(f"첫 센터로 {name}을(를) 고른다.")
        else:
            self.msg_action(f"{name}의 최근접 거리 {distance:.2f}가 가장 크므로 다음 센터로 고른다.")
        if self.is_max_speed() or self.running_to_section:
            self.wait(700)
        else:
            self._animate_update(700)

    def _move_point(self, index, previous_owner):
        if previous_owner is not None:
            self.cluster_members[previous_owner].remove(index)
            self.dirty_circles.add(previous_owner)
        self.cluster_members[self.active_center].add(index)
        self.dirty_circles.add(self.active_center)

    def compare(self, index, previous, candidate, changed, previous_owner):
        if changed:
            self._move_point(index, previous_owner)
        if self.is_max_speed() or self.running_to_section:
            return
        self.active_point = index
        self.previous_owner = previous_owner if changed else None
        old = "미배정" if previous == inf else f"{previous:.2f}"
        if self.previous_owner is not None:
            old_name = self.names[self.previous_owner]
            new_name = self.names[self.active_center]
            self.msg_action(f"{self.names[index]} · {old_name}까지 {old} → {new_name}까지 {candidate:.2f} · 센터 변경")
        else:
            decision = "갱신" if changed else "유지"
            self.msg_action(f"{self.names[index]} · 기존 거리 {old} · 새 센터까지 {candidate:.2f} · {decision}")
        if changed:
            self._animate_update(600)
        else:
            self.wait(600)

    def _animate_update(self, duration):
        previous = {center: self.cluster_circles.get(center) for center in self.dirty_circles}
        self._update_circles()
        transitions = {}
        for center, start in previous.items():
            end = self.cluster_circles[center]
            if start is None:
                start = (end[0], end[1], 0)
            if start != end:
                transitions[center] = (start, end)
        if not transitions and self.previous_owner is None:
            self.wait(duration)
            return

        frames = max(2, min(12, round(duration * 0.06 / self.speed)))
        try:
            for frame in range(1, frames + 1):
                if self.stopped() or self.is_max_speed() or self.running_to_section:
                    break
                progress = frame / frames
                progress = progress * progress * (3 - 2 * progress)
                self.link_progress = progress
                self.animated_circles = {
                    center: tuple(a + (b - a) * progress for a, b in zip(start, end))
                    for center, (start, end) in transitions.items()
                }
                self.wait(duration / frames)
        finally:
            self.animated_circles.clear()
            self.link_progress = 1.0

    def finish_center(self, next_center, max_nearest_distance):
        self.active_center = None
        self.active_point = None
        self.previous_owner = None
        self.next_center = next_center
        self.max_nearest_distance = max_nearest_distance
        if next_center is None:
            self.msg_action("모든 점이 센터로 선택되었다.")
        else:
            self.msg_action(f"최대 최근접 거리 {max_nearest_distance:.2f} · 다음 센터 후보 {self.names[next_center]}")
        self.draw()
        self.section_end()

    def _handle_key(self, key, mod=0):
        if key == pygame.K_n:
            if self.next_center is not None and not self.stopped():
                self.requested_action = "next_center"
        elif key == pygame.K_h:
            self.explanation_hidden = not self.explanation_hidden
            self._fit_map()
        elif key == pygame.K_l:
            self.show_links = not self.show_links
        elif key == pygame.K_c:
            self.show_circles = not self.show_circles
        else:
            super()._handle_key(key, mod)

    def _screen_point(self, point):
        return self.view.point(self.origin_x + (point.x - self.min_x) * self.scale,
                               self.origin_y - (point.y - self.min_y) * self.scale)

    def _nearest_record(self, index):
        if self.nearest_is_list:
            return self.nearest[index]
        entry = self.nearest.get(index)
        if entry is not None:
            negative_distance, owner = entry
            return -negative_distance, owner
        if index in self.centers:
            return 0, index
        return inf, None

    def _update_circles(self):
        for center in self.dirty_circles:
            points = [(self.points[i].x, self.points[i].y) for i in sorted(self.cluster_members[center])]
            self.cluster_circles[center] = welzl(points)
        self.dirty_circles.clear()

    def draw_content(self):
        if not hasattr(self, "points"):
            return
        self.text(self.title, 55, 29, 42, bold=True)
        self.text(f"점 {len(self.points)}개 · 센터 {len(self.centers)}개", 310, 43, 24)
        self.text(self.messages["dataset"], 655, 46, 19, colors.TEXT_MUTED)
        if self.max_nearest_distance is not None:
            self.right_text(f"최대 최근접 거리 {self.max_nearest_distance:.2f}", 1545, 43, 23, colors.YELLOW)
        self.rect(*self.plane_rect, colors.PANEL_DARK, colors.BORDER)
        if not self.points:
            return

        clip = self.screen.get_clip()
        self.screen.set_clip(self.plane_screen_rect())
        points = [self._screen_point(point) for point in self.points]
        nearest = [self._nearest_record(index) for index in range(len(points))]
        self._update_circles()
        display_circles = self.cluster_circles | self.animated_circles
        if self.show_circles:
            for center, (x, y, radius) in display_circles.items():
                origin = self._screen_point(SimpleNamespace(x=x, y=y))
                # 반지름이 0인 원도 센터 강조 테두리 바깥에 표시한다.
                marker_radius = self.view.length(max(19, radius * self.scale))
                pygame.draw.circle(self.screen, self.center_colors[center], origin,
                                   marker_radius, self.view.length(1))
        if self.show_links:
            for index, (_, owner) in enumerate(nearest):
                if owner is not None and index != owner:
                    if index == self.active_point and self.previous_owner is not None:
                        continue
                    color = tuple((channel + base * 2) // 3
                                  for channel, base in zip(self.center_colors[owner], colors.PANEL_DARK))
                    pygame.draw.line(self.screen, color, points[index], points[owner])
        if self.active_point is not None:
            origin = pygame.Vector2(points[self.active_point])
            target = pygame.Vector2(points[self.active_center])
            if self.previous_owner is not None:
                progress = self.link_progress
                old_target = pygame.Vector2(points[self.previous_owner])
                if progress < 1:
                    pygame.draw.line(self.screen, colors.ORANGE, origin, origin.lerp(old_target, 1 - progress),
                                     self.view.length(2))
                target = origin.lerp(target, progress)
            pygame.draw.line(self.screen, colors.YELLOW, origin, target, self.view.length(2))

        selected = set(self.centers)
        for index, position in enumerate(points):
            center = index in selected or index == self.active_center
            distance, owner = nearest[index]
            color = self.center_colors.get(owner, colors.TEXT_MUTED)
            if center:
                color = self.center_colors[index]
            radius = self.view.length(9 if center else 5)
            pygame.draw.circle(self.screen, color, position, radius)
            if index in (self.active_center, self.active_point, self.next_center):
                pygame.draw.circle(self.screen, colors.YELLOW, position, radius + self.view.length(5),
                                   self.view.length(2))
            if center or index in (self.active_point, self.next_center) or len(points) <= 16:
                label = self.font(18 if center else 16, center).render(self.names[index], True, colors.TEXT)
                self.screen.blit(label, (position[0] + radius + self.view.length(5),
                                         position[1] - label.get_height() // 2))
            if center:
                circle = display_circles.get(index)
                value = f"r={circle[2]:.1f}" if circle is not None else None
            else:
                value = f"{distance:.1f}" if owner is not None else None
            if value is not None:
                label = self.font(14).render(value, True, color)
                self.screen.blit(label, (position[0] - label.get_width() // 2,
                                         position[1] + radius + self.view.length(3)))
        self.screen.set_clip(clip)
        self.draw_plane_controls()

    def _draw_messages(self):
        if not self.explanation_hidden:
            self.text(self.messages["action"], 55, 805, 24)
        self.text("N: 센터 추가  R: 다시 시작  D/Shift+D: 데이터  L: 연결선  C: 최소 원  H: 설명  1–9: 속도",
                  55, 858, 18, colors.TEXT_MUTED)
