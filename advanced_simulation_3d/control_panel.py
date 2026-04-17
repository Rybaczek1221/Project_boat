"""
Simple diagnostic panel shown in VPython caption area.
"""

from vpython import wtext


class ControlPanel:
    def __init__(self):
        self.header = wtext(text="")
        self.body = wtext(text="")

    def set_controls_info(self):
        self.header.text = (
            "\nControls: [S] START  [X] STOP  [R] RESET  [A] ADD OBSTACLE  "
            "[D] REMOVE OBSTACLE  [C] CHANGE SPEED\n\n"
        )

    def update(self, distance, speed, heading, state, battery_level):
        self.body.text = (
            f"system_state: {state}\n"
            f"distance_to_obstacle: {distance:.2f}\n"
            f"current_speed: {speed:.3f}\n"
            f"heading_angle: {heading:.3f}\n"
            f"battery_level: {battery_level:.1f}%\n"
        )
