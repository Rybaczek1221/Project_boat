"""
Main entry point for the VPython 3D autonomous boat simulation.
Run with: python main.py
"""

import math
from vpython import scene, rate, wtext, vector

import config
from boat import Boat
from sensor import Sensor
from environment import Environment


STATE_FORWARD = "FORWARD"
STATE_STOP = "STOP"
STATE_SCANNING = "SCANNING"
STATE_TURN_LEFT = "TURN LEFT"
STATE_TURN_RIGHT = "TURN RIGHT"


def setup_scene():
    scene.title = config.SCENE_TITLE
    scene.width = config.SCENE_WIDTH
    scene.height = config.SCENE_HEIGHT
    scene.background = config.SCENE_BACKGROUND
    scene.center = vector(0.0, 1.0, 0.0)
    scene.range = 42
    scene.append_to_caption("\n")


class Controller:
    """Implements obstacle avoidance state machine for demo purposes."""

    def __init__(self, boat, sensor, environment):
        self.boat = boat
        self.sensor = sensor
        self.environment = environment

        self.state = STATE_FORWARD
        self.state_timer = 0.0

        self.base_heading = boat.heading
        self.target_heading = boat.heading
        self.left_distance = config.SENSOR_MAX_RANGE
        self.right_distance = config.SENSOR_MAX_RANGE
        self.scan_phase = "LEFT_DONE"

        self.status_text = wtext(text=self._format_status(config.SENSOR_MAX_RANGE))

    def update(self, dt):
        distance_front = self.sensor.read_front_distance()

        if self.state == STATE_FORWARD:
            self.boat.set_alert(False)
            self.boat.move_forward(config.BOAT_BASE_SPEED, drift=config.CURRENT_VECTOR)
            self.boat.set_position(self.environment.clamp_to_area(self.boat.pos))

            if distance_front <= config.SAFE_DISTANCE:
                self.state = STATE_STOP
                self.state_timer = config.STOP_TIME
                self.base_heading = self.boat.heading

        elif self.state == STATE_STOP:
            self.boat.set_alert(True)
            self.state_timer -= dt
            if self.state_timer <= 0.0:
                self.state = STATE_TURN_LEFT
                self.target_heading = self._wrap(self.base_heading + config.SCAN_ANGLE)

        elif self.state == STATE_TURN_LEFT:
            self.boat.set_alert(True)
            reached = self.boat.rotate_towards(self.target_heading, config.BOAT_TURN_SPEED, dt)
            if reached:
                self.left_distance = self.sensor.read_front_distance()
                self.state = STATE_SCANNING
                self.scan_phase = "LEFT_DONE"
                self.state_timer = config.SCAN_HOLD_TIME

        elif self.state == STATE_SCANNING:
            self.boat.set_alert(True)
            self.state_timer -= dt
            if self.state_timer <= 0.0:
                if self.scan_phase == "LEFT_DONE":
                    self.state = STATE_TURN_RIGHT
                    self.target_heading = self._wrap(self.base_heading - config.SCAN_ANGLE)
                else:
                    # Decision phase: choose more open side and continue.
                    if self.left_distance >= self.right_distance:
                        self.target_heading = self._wrap(self.base_heading + config.FINAL_TURN_ANGLE)
                    else:
                        self.target_heading = self._wrap(self.base_heading - config.FINAL_TURN_ANGLE)
                    self.boat.rotate_towards(self.target_heading, config.BOAT_TURN_SPEED, dt)
                    self.state = STATE_FORWARD

        elif self.state == STATE_TURN_RIGHT:
            self.boat.set_alert(True)
            reached = self.boat.rotate_towards(self.target_heading, config.BOAT_TURN_SPEED, dt)
            if reached:
                self.right_distance = self.sensor.read_front_distance()
                self.state = STATE_SCANNING
                self.scan_phase = "RIGHT_DONE"
                self.state_timer = config.SCAN_HOLD_TIME

        self.status_text.text = self._format_status(distance_front)

    def _format_status(self, front_distance):
        return (
            f"State: {self.state}\n"
            f"Front distance: {front_distance:.2f}\n"
            f"Left scan: {self.left_distance:.2f}\n"
            f"Right scan: {self.right_distance:.2f}\n"
            f"Safe threshold: {config.SAFE_DISTANCE:.2f}\n"
            f"Current: ({config.CURRENT_VECTOR.x:.3f}, {config.CURRENT_VECTOR.z:.3f})\n"
            f"Mode: {config.ENV_MODE}\n"
        )

    @staticmethod
    def _wrap(angle):
        while angle > math.pi:
            angle -= 2.0 * math.pi
        while angle < -math.pi:
            angle += 2.0 * math.pi
        return angle

    @staticmethod
    def _same_heading(a, b, eps=1e-3):
        return abs(a - b) <= eps


def main():
    setup_scene()
    env = Environment()
    boat = Boat()
    sensor = Sensor(boat=boat, environment=env)
    controller = Controller(boat=boat, sensor=sensor, environment=env)

    while True:
        rate(config.FPS)
        controller.update(config.DT)


if __name__ == "__main__":
    main()
