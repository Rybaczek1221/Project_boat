"""
Advanced 3D simulation entry point.

This demo focuses on control-system behavior, not full hydrodynamic physics.
"""

from vpython import scene, rate, sphere, vector

import config
from boat import Boat
from environment import Environment
from sensor import Sensor
from navigation import NavigationController, STATE_FORWARD
from control_panel import ControlPanel
from logger import SimulationLogger


class SimulationApp:
    def __init__(self):
        self.sim_time = 0.0
        self.battery_level = config.BATTERY_CAPACITY

        self.env = Environment()
        self.boat = Boat()
        self.sensor = Sensor(self.boat, self.env)
        self.nav = NavigationController(self.boat, self.sensor)
        self.panel = ControlPanel()
        self.logger = SimulationLogger()

        self.trace_points = []
        self.trace_counter = 0

        self._setup_scene()

    def _setup_scene(self):
        scene.title = config.SCENE_TITLE
        scene.width = config.SCENE_WIDTH
        scene.height = config.SCENE_HEIGHT
        scene.background = config.SCENE_BACKGROUND
        scene.center = vector(0.0, 1.0, 0.0)
        scene.range = 75

        self.panel.set_controls_info()

        scene.bind("keydown", self._on_key)

    def _on_key(self, evt):
        key = evt.key.lower()

        if key == "s":
            self.nav.set_running(True)
        elif key == "x":
            self.nav.set_running(False)
        elif key == "r":
            self._reset_simulation()
        elif key == "a":
            self.env.add_random_obstacle()
        elif key == "d":
            self.env.remove_last_obstacle()
        elif key == "c":
            self.boat.speed += 0.05
            if self.boat.speed > config.MAX_SPEED:
                self.boat.speed = 0.08

    def _reset_simulation(self):
        self.boat.pos = vector(config.BOAT_START_POS.x, config.BOAT_START_POS.y, config.BOAT_START_POS.z)
        self.boat.heading = 0.0
        self.boat.speed = config.MAX_SPEED * 0.65
        self.boat.set_position(self.boat.pos)
        self.nav.reset()
        self.battery_level = config.BATTERY_CAPACITY

        for p in self.trace_points:
            p.visible = False
        self.trace_points.clear()
        self.trace_counter = 0

    def _update_battery(self):
        drain = 0.006 * (self.boat.speed / max(config.MAX_SPEED, 0.001))
        if self.nav.state == STATE_FORWARD and self.nav.running:
            self.battery_level = max(0.0, self.battery_level - drain)

    def _update_trace(self):
        self.trace_counter += 1
        if self.trace_counter % 4 == 0:
            point = sphere(pos=self.boat.pos + vector(0, -0.2, 0), radius=0.12, color=vector(0.1, 0.1, 0.1), opacity=0.65)
            self.trace_points.append(point)

            if len(self.trace_points) > 500:
                old = self.trace_points.pop(0)
                old.visible = False

    def run(self):
        try:
            while True:
                rate(config.FPS)
                self.sim_time += config.DT

                distance = self.nav.update(config.DT)
                self.boat.set_position(self.env.clamp_to_area(self.boat.pos))

                self._update_battery()
                self._update_trace()

                self.panel.update(
                    distance=distance,
                    speed=self.boat.speed if self.nav.running else 0.0,
                    heading=self.boat.heading,
                    state=self.nav.state,
                    battery_level=self.battery_level,
                )

                self.logger.log(
                    sim_time=self.sim_time,
                    distance=distance,
                    speed=self.boat.speed if self.nav.running else 0.0,
                    heading=self.boat.heading,
                    state=self.nav.state,
                )
        finally:
            self.logger.close()


def main():
    app = SimulationApp()
    app.run()


if __name__ == "__main__":
    main()
