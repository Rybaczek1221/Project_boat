"""
Boat model with hull, rudder, motor, sensor block and electronics cover.
"""

import math
from vpython import box, cylinder, cone, arrow, vector

import config


class Boat:
    def __init__(self):
        self.pos = vector(config.BOAT_START_POS.x, config.BOAT_START_POS.y, config.BOAT_START_POS.z)
        self.heading = 0.0
        self.speed = config.MAX_SPEED * 0.65

        self.hull = box(pos=self.pos, size=config.BOAT_HULL_SIZE, color=config.COLOR_IDLE, opacity=0.95)

        self.cover = box(
            pos=self.pos + vector(0.2, config.BOAT_HULL_SIZE.y * 0.42, 0.0),
            size=config.COVER_SIZE,
            color=vector(0.75, 0.87, 0.97),
            opacity=0.45,
        )

        self.motor = cylinder(
            pos=self.pos - vector(config.BOAT_HULL_SIZE.x * 0.5, 0.0, 0.0),
            axis=vector(-0.8, 0.0, 0.0),
            radius=0.3,
            color=vector(0.25, 0.25, 0.25),
        )

        self.rudder = box(
            pos=self.pos - vector(config.BOAT_HULL_SIZE.x * 0.55, 0.3, 0.0),
            size=config.RUDDER_SIZE,
            color=vector(0.2, 0.2, 0.2),
        )

        self.sensor_block = box(
            pos=self.pos + vector(config.BOAT_HULL_SIZE.x * 0.52, 0.35, 0.0),
            size=config.SENSOR_SIZE,
            color=vector(0.2, 0.2, 0.2),
        )

        self.direction_arrow = arrow(
            pos=self.pos + vector(0.0, config.BOAT_HULL_SIZE.y * 0.8, 0.0),
            axis=vector(config.BOAT_HULL_SIZE.x * 0.9, 0.0, 0.0),
            shaftwidth=0.2,
            color=vector(0.05, 0.05, 0.05),
        )

    def forward_vector(self):
        return vector(math.cos(self.heading), 0.0, math.sin(self.heading)).norm()

    def move(self, dt):
        self.pos = self.pos + self.forward_vector() * self.speed * (dt / config.DT)
        self._sync_visual()

    def rotate_towards(self, target_heading, dt):
        error = self._angle_diff(target_heading, self.heading)
        max_step = config.TURN_SPEED_RAD * dt

        if abs(error) <= max_step:
            self.heading = target_heading
            self._sync_visual()
            return True

        self.heading += max_step if error > 0.0 else -max_step
        self.heading = self._wrap(self.heading)
        self._sync_visual()
        return False

    def set_position(self, new_pos):
        self.pos = vector(new_pos.x, self.pos.y, new_pos.z)
        self._sync_visual()

    def set_state_color(self, state):
        if state in ("FORWARD",):
            self.hull.color = config.COLOR_FORWARD
        elif state in ("SCAN", "TURN LEFT", "TURN RIGHT"):
            self.hull.color = config.COLOR_SCANNING
        elif state in ("STOP",):
            self.hull.color = config.COLOR_OBSTACLE
        else:
            self.hull.color = config.COLOR_IDLE

    def _sync_visual(self):
        fwd = self.forward_vector()
        stern = self.pos - fwd * (config.BOAT_HULL_SIZE.x * 0.5)
        bow = self.pos + fwd * (config.BOAT_HULL_SIZE.x * 0.5)

        self.hull.pos = self.pos
        self.cover.pos = self.pos + vector(0.2 * fwd.x, config.BOAT_HULL_SIZE.y * 0.42, 0.2 * fwd.z)

        self.motor.pos = stern
        self.motor.axis = -fwd * 0.8

        self.rudder.pos = stern - fwd * 0.25 + vector(0.0, 0.3, 0.0)
        self.sensor_block.pos = bow + vector(0.0, 0.35, 0.0)

        self.direction_arrow.pos = self.pos + vector(0.0, config.BOAT_HULL_SIZE.y * 0.8, 0.0)
        self.direction_arrow.axis = fwd * (config.BOAT_HULL_SIZE.x * 0.9)

    @staticmethod
    def _wrap(angle):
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
