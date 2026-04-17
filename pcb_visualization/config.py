"""
Configuration for conceptual PCB 3D viewer.
"""

from vpython import vector, color

SCENE_TITLE = "PCB Concept Viewer - Autonomous Boat"
SCENE_WIDTH = 1200
SCENE_HEIGHT = 760
SCENE_BACKGROUND = vector(0.95, 0.97, 1.0)

BOARD_LENGTH = 90.0
BOARD_WIDTH = 60.0
BOARD_THICKNESS = 1.6
BOARD_COLOR = vector(0.05, 0.45, 0.25)

LABEL_COLOR = color.white
TEXT_HEIGHT = 8

# Camera presets
VIEW_3D_POS = vector(120, 85, 120)
VIEW_TOP_POS = vector(0, 180, 0)
VIEW_SIDE_POS = vector(140, 40, 0)

# Simplified components and dimensions in mm-like units
COMPONENTS = [
    {
        "name": "STM32 MCU",
        "type": "box",
        "pos": vector(-10, 3.0, 0),
        "size": vector(14, 2.0, 14),
        "color": vector(0.15, 0.15, 0.15),
    },
    {
        "name": "Motor Driver",
        "type": "box",
        "pos": vector(20, 3.6, -10),
        "size": vector(18, 3.2, 14),
        "color": vector(0.35, 0.2, 0.1),
    },
    {
        "name": "5V Regulator",
        "type": "box",
        "pos": vector(25, 3.4, 14),
        "size": vector(12, 2.8, 10),
        "color": vector(0.2, 0.2, 0.35),
    },
    {
        "name": "Power Connector",
        "type": "header",
        "pos": vector(-38, 3.4, 20),
        "size": vector(10, 2.8, 6),
        "pins": 2,
        "color": vector(0.08, 0.08, 0.08),
    },
    {
        "name": "SWD Programming",
        "type": "header",
        "pos": vector(-36, 3.2, -20),
        "size": vector(12, 2.4, 5),
        "pins": 4,
        "color": vector(0.08, 0.08, 0.08),
    },
    {
        "name": "Sensor Header",
        "type": "header",
        "pos": vector(38, 3.2, 20),
        "size": vector(10, 2.4, 5),
        "pins": 4,
        "color": vector(0.08, 0.08, 0.08),
    },
    {
        "name": "Servo Header",
        "type": "header",
        "pos": vector(38, 3.2, 0),
        "size": vector(8, 2.4, 5),
        "pins": 3,
        "color": vector(0.08, 0.08, 0.08),
    },
    {
        "name": "Motor Header",
        "type": "header",
        "pos": vector(38, 3.2, -18),
        "size": vector(8, 2.4, 5),
        "pins": 2,
        "color": vector(0.08, 0.08, 0.08),
    },
    {
        "name": "Input Capacitor",
        "type": "cylinder",
        "pos": vector(8, 3.6, 18),
        "radius": 2.4,
        "height": 4.4,
        "color": vector(0.1, 0.1, 0.1),
    },
    {
        "name": "Output Capacitor",
        "type": "cylinder",
        "pos": vector(12, 3.6, -18),
        "radius": 2.0,
        "height": 4.2,
        "color": vector(0.1, 0.1, 0.1),
    },
]
