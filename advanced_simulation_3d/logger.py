"""
CSV logger for simulation telemetry.
"""

import csv
from pathlib import Path

import config


class SimulationLogger:
    def __init__(self):
        self.path = Path(__file__).resolve().parent / config.LOG_FILE
        self.file = self.path.open("w", newline="", encoding="utf-8")
        self.writer = csv.writer(self.file)
        self.writer.writerow(["time", "distance", "speed", "heading", "state"])

    def log(self, sim_time, distance, speed, heading, state):
        self.writer.writerow([
            f"{sim_time:.2f}",
            f"{distance:.2f}",
            f"{speed:.3f}",
            f"{heading:.3f}",
            state,
        ])

    def close(self):
        if not self.file.closed:
            self.file.close()
