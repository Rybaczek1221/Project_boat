"""
Boat visual model and movement utilities.
"""

import math
from vpython import box, arrow, vector, color

import config


class Boat:
    """Simple boat represented by a box and a direction arrow."""

    def __init__(self):
        self.pos = vector(config.BOAT_START_POS.x, config.BOAT_START_POS.y, config.BOAT_START_POS.z)
        self.heading = 0.0

        self.body = box(
            pos=self.pos,
            size=config.BOAT_SIZE,
            color=config.BOAT_FORWARD_COLOR,
            opacity=0.95,
        )

        self.dir_arrow = arrow(
            pos=self.pos + vector(0.0, config.BOAT_SIZE.y * 0.8, 0.0),
            axis=vector(config.BOAT_SIZE.x * 0.9, 0.0, 0.0),
            color=color.black,
            shaftwidth=0.18,
        )

    def forward_vector(self):
        return vector(math.cos(self.heading), 0.0, math.sin(self.heading)).norm()

    def move_forward(self, speed, drift=None):
        if drift is None:
            drift = vector(0.0, 0.0, 0.0)

        self.pos = self.pos + self.forward_vector() * speed + drift
        self._sync_visual()

    def set_position(self, new_pos):
        self.pos = vector(new_pos.x, self.pos.y, new_pos.z)
        self._sync_visual()

    def rotate_towards(self, target_heading, turn_speed, dt):
        """Rotate smoothly to target heading. Returns True when target reached."""
        error = self._angle_diff(target_heading, self.heading)
        max_step = turn_speed * dt

        if abs(error) <= max_step:
            self.heading = target_heading
            self._sync_visual()
            return True

        self.heading += max_step if error > 0.0 else -max_step
        self.heading = self._wrap_angle(self.heading)
        self._sync_visual()
        return False

    def set_alert(self, is_alert):
        self.body.color = config.BOAT_ALERT_COLOR if is_alert else config.BOAT_FORWARD_COLOR

    def _sync_visual(self):
        self.body.pos = self.pos
        self.dir_arrow.pos = self.pos + vector(0.0, config.BOAT_SIZE.y * 0.8, 0.0)
        self.dir_arrow.axis = self.forward_vector() * (config.BOAT_SIZE.x * 0.9)

    @staticmethod
    def _wrap_angle(angle):
        while angle > math.pi:
            angle -= 2.0 * math.pi
        while angle < -math.pi:
            angle += 2.0 * math.pi
        return angle

    @staticmethod
    def _angle_diff(target, current):
        diff = target - current
        while diff > math.pi:
            diff -= 2.0 * math.pi
        while diff < -math.pi:
            diff += 2.0 * math.pi
        return diff
