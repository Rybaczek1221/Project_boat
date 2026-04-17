# Advanced Simulation 3D

This module provides an advanced educational 3D demonstration of an autonomous boat control system.
It focuses on algorithm behavior and diagnostics, with simplified physical modeling.

## Folder structure

- main.py: simulation app and event loop.
- boat.py: boat model (hull, rudder, motor, sensor, cover).
- environment.py: water area, boundaries, obstacle management.
- sensor.py: beam and detection cone visualization.
- navigation.py: system state machine and obstacle avoidance logic.
- control_panel.py: diagnostic panel text.
- logger.py: CSV data logger.
- config.py: core simulation constants.

## Install dependencies

```bash
pip install vpython
```

## Run

From this folder:

```bash
python main.py
```

A log file is created automatically:

- simulation_log.csv

## System flow represented

- INIT
- FORWARD
- distance measurement
- obstacle detection
- STOP
- SCAN (left/right)
- choose direction
- turn and continue

## Controls

- S: START
- X: STOP
- R: RESET
- A: ADD OBSTACLE
- D: REMOVE OBSTACLE
- C: CHANGE SPEED

## Diagnostic panel values

- system_state
- distance_to_obstacle
- current_speed
- heading_angle
- battery_level

## Visual features

- water plane
- boat model with subcomponents
- obstacle set
- direction arrow
- trajectory trace
- sensor beam + detection cone
- state color coding:
  - green: FORWARD
  - red: obstacle/stop
  - yellow: scanning/turning

## Limitations

- No advanced fluid dynamics.
- No realistic thrust or inertia model.
- Obstacles are simple axis-aligned blocks.
- Sensor model is simplified distance sampling.

## How to extend

- Add waypoint navigation.
- Add multiple sensors.
- Add adaptive speed control.
- Add map memory and local planning.
