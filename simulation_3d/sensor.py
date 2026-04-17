"""
Sensor abstraction for obstacle distance reading and line visualization.
"""

from vpython import cylinder, vector

import config


class Sensor:
    """Simple front sensor with a visible beam line."""

    def __init__(self, boat, environment):
        self.boat = boat
        self.environment = environment
        self.last_distance = config.SENSOR_MAX_RANGE

        self.beam = cylinder(
            pos=self.boat.pos + vector(0.0, 0.4, 0.0),
            axis=self.boat.forward_vector() * config.SENSOR_MAX_RANGE,
            radius=config.SENSOR_LINE_RADIUS,
            color=config.SENSOR_LINE_COLOR,
            opacity=0.85,
        )

    def read_front_distance(self):
        origin = self.boat.pos + vector(0.0, 0.2, 0.0)
        direction = self.boat.forward_vector()

        distance = self.environment.distance_in_direction(
            origin=origin,
            direction=direction,
            max_range=config.SENSOR_MAX_RANGE,
            step=config.SENSOR_STEP,
        )
        self.last_distance = distance
        self._update_beam(distance)
        return distance

    def _update_beam(self, distance):
        self.beam.pos = self.boat.pos + vector(0.0, 0.4, 0.0)
        self.beam.axis = self.boat.forward_vector() * max(distance, 0.05)
