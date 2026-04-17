"""
Sensor model with beam and detection cone visualization.
"""

import math
from vpython import cylinder, cone, vector

import config


class Sensor:
    def __init__(self, boat, environment):
        self.boat = boat
        self.environment = environment
        self.last_distance = config.SENSOR_RANGE

        self.beam = cylinder(
            pos=self._sensor_origin(),
            axis=self.boat.forward_vector() * config.SENSOR_RANGE,
            radius=config.SENSOR_LINE_RADIUS,
            color=config.SENSOR_LINE_COLOR,
            opacity=0.9,
        )

        self.det_cone = cone(
            pos=self._sensor_origin(),
            axis=self.boat.forward_vector() * config.SENSOR_RANGE,
            radius=config.SENSOR_CONE_RADIUS,
            color=config.SENSOR_LINE_COLOR,
            opacity=config.SENSOR_CONE_OPACITY,
        )

    def _sensor_origin(self):
        return self.boat.pos + self.boat.forward_vector() * (config.BOAT_HULL_SIZE.x * 0.52) + vector(0.0, 0.35, 0.0)

    def read_distance(self):
        origin = self._sensor_origin()
        direction = self.boat.forward_vector()

        distance = self.environment.distance_in_direction(
            origin=origin,
            direction=direction,
            max_range=config.SENSOR_RANGE,
            step=config.SENSOR_STEP,
        )
        self.last_distance = distance
        self.update_visual(distance)
        return distance

    def read_distance_at_heading(self, heading):
        direction = vector(math.cos(heading), 0.0, math.sin(heading)).norm()
        origin = self._sensor_origin()
        return self.environment.distance_in_direction(origin, direction, config.SENSOR_RANGE, config.SENSOR_STEP)

    def update_visual(self, distance):
        origin = self._sensor_origin()
        fwd = self.boat.forward_vector()
        beam_len = max(distance, 0.08)

        self.beam.pos = origin
        self.beam.axis = fwd * beam_len

        self.det_cone.pos = origin
        self.det_cone.axis = fwd * config.SENSOR_RANGE

        is_alert = distance <= config.SAFE_DISTANCE
        color = config.SENSOR_ALERT_COLOR if is_alert else config.SENSOR_LINE_COLOR
        self.beam.color = color
        self.det_cone.color = color
