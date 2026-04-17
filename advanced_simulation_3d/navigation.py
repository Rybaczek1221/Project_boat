"""
Navigation state machine for autonomous obstacle avoidance.
"""

import math

import config


STATE_INIT = "INIT"
STATE_FORWARD = "FORWARD"
STATE_STOP = "STOP"
STATE_SCAN = "SCAN"
STATE_TURN_LEFT = "TURN LEFT"
STATE_TURN_RIGHT = "TURN RIGHT"


class NavigationController:
    def __init__(self, boat, sensor):
        self.boat = boat
        self.sensor = sensor

        self.state = STATE_INIT
        self.timer = 0.8

        self.base_heading = self.boat.heading
        self.target_heading = self.boat.heading
        self.left_distance = config.SENSOR_RANGE
        self.right_distance = config.SENSOR_RANGE
        self.scan_phase = "NONE"

        self.running = False

    def set_running(self, value):
        self.running = value
        if value and self.state == STATE_INIT:
            self.state = STATE_FORWARD
        if not value:
            self.state = STATE_STOP
            self.timer = 0.0

    def reset(self):
        self.state = STATE_INIT
        self.timer = 0.8
        self.base_heading = self.boat.heading
        self.target_heading = self.boat.heading
        self.left_distance = config.SENSOR_RANGE
        self.right_distance = config.SENSOR_RANGE
        self.scan_phase = "NONE"

    def update(self, dt):
        distance = self.sensor.read_distance()

        if not self.running:
            self.boat.set_state_color(STATE_STOP)
            return distance

        if self.state == STATE_INIT:
            self.timer -= dt
            if self.timer <= 0.0:
                self.state = STATE_FORWARD

        elif self.state == STATE_FORWARD:
            self.boat.set_state_color(STATE_FORWARD)
            self.boat.move(dt)

            if distance <= config.SAFE_DISTANCE:
                self.state = STATE_STOP
                self.timer = 0.5
                self.base_heading = self.boat.heading

        elif self.state == STATE_STOP:
            self.boat.set_state_color(STATE_STOP)
            self.timer -= dt
            if self.timer <= 0.0:
                self.state = STATE_TURN_LEFT
                self.target_heading = self._wrap(self.base_heading + config.TURN_ANGLE)

        elif self.state == STATE_TURN_LEFT:
            self.boat.set_state_color(STATE_SCAN)
            if self.boat.rotate_towards(self.target_heading, dt):
                self.left_distance = self.sensor.read_distance()
                self.state = STATE_SCAN
                self.scan_phase = "LEFT_DONE"
                self.timer = config.SCAN_TIME

        elif self.state == STATE_TURN_RIGHT:
            self.boat.set_state_color(STATE_SCAN)
            if self.boat.rotate_towards(self.target_heading, dt):
                self.right_distance = self.sensor.read_distance()
                self.state = STATE_SCAN
                self.scan_phase = "RIGHT_DONE"
                self.timer = config.SCAN_TIME

        elif self.state == STATE_SCAN:
            self.boat.set_state_color(STATE_SCAN)
            self.timer -= dt

            if self.timer <= 0.0:
                if self.scan_phase == "LEFT_DONE":
                    self.state = STATE_TURN_RIGHT
                    self.target_heading = self._wrap(self.base_heading - config.TURN_ANGLE)
                else:
                    if self.left_distance >= self.right_distance:
                        self.state = STATE_TURN_LEFT
                        self.target_heading = self._wrap(self.base_heading + config.TURN_ANGLE * 0.8)
                    else:
                        self.state = STATE_TURN_RIGHT
                        self.target_heading = self._wrap(self.base_heading - config.TURN_ANGLE * 0.8)
                    self.base_heading = self.target_heading
                    self.state = STATE_FORWARD

        return distance

    @staticmethod
    def _wrap(angle):
        while angle > math.pi:
            angle -= 2.0 * math.pi
        while angle < -math.pi:
            angle += 2.0 * math.pi
        return angle
