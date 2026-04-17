"""
Global configuration for the 3D autonomous boat demo.
"""

from vpython import vector, color

# Scene
SCENE_TITLE = "Autonomous Boat - 3D Algorithm Demo"
SCENE_WIDTH = 1200
SCENE_HEIGHT = 720
SCENE_BACKGROUND = vector(0.92, 0.96, 1.0)

# Water plane
WATER_SIZE_X = 120
WATER_SIZE_Z = 120
WATER_Y = 0.0
WATER_THICKNESS = 0.2
WATER_COLOR = vector(0.35, 0.6, 0.95)

# Navigation area (closed boundary inside water)
NAV_MARGIN = 4.0
BOUNDARY_WALL_HEIGHT = 2.6
BOUNDARY_WALL_THICKNESS = 1.2
BOUNDARY_COLOR = vector(0.2, 0.35, 0.25)

# Environment type and weak current
ENV_MODE = "RIVER"  # RIVER or LAKE
CURRENT_VECTOR = vector(0.03, 0.0, 0.004)

# Boat geometry and movement
BOAT_SIZE = vector(4.0, 1.0, 2.0)
BOAT_START_POS = vector(-45.0, 0.7, 0.0)
BOAT_BASE_SPEED = 0.22
BOAT_TURN_SPEED = 1.8  # rad/s
BOAT_FORWARD_COLOR = color.blue
BOAT_ALERT_COLOR = color.red

# Obstacle setup
OBSTACLE_COLOR = vector(0.7, 0.2, 0.2)
OBSTACLE_HEIGHT = 2.2
OBSTACLE_LIST = [
    {"pos": vector(-10.0, 1.1, 0.0), "size": vector(4.0, OBSTACLE_HEIGHT, 4.0)},
    {"pos": vector(15.0, 1.1, 8.0), "size": vector(5.0, OBSTACLE_HEIGHT, 5.0)},
    {"pos": vector(28.0, 1.1, -10.0), "size": vector(6.0, OBSTACLE_HEIGHT, 6.0)},
    {"pos": vector(42.0, 1.1, 5.0), "size": vector(4.5, OBSTACLE_HEIGHT, 4.5)},
]

# Optional river banks and channel obstacles.
RIVER_BANKS = [
    {"pos": vector(0.0, 1.1, 21.0), "size": vector(112.0, OBSTACLE_HEIGHT, 12.0)},
    {"pos": vector(0.0, 1.1, -21.0), "size": vector(112.0, OBSTACLE_HEIGHT, 12.0)},
]

RIVER_CHANNEL_OBSTACLES = [
    {"pos": vector(-4.0, 1.1, 7.0), "size": vector(7.0, OBSTACLE_HEIGHT, 5.0)},
    {"pos": vector(12.0, 1.1, -7.0), "size": vector(8.0, OBSTACLE_HEIGHT, 5.0)},
    {"pos": vector(30.0, 1.1, 5.0), "size": vector(7.0, OBSTACLE_HEIGHT, 6.0)},
]

# Sensor
SENSOR_MAX_RANGE = 22.0
SENSOR_STEP = 0.4
SAFE_DISTANCE = 9.0
SENSOR_LINE_RADIUS = 0.07
SENSOR_LINE_COLOR = color.yellow

# Scan and decision logic
SCAN_ANGLE = 0.7      # ~40 degrees
FINAL_TURN_ANGLE = 0.55  # ~31 degrees
STOP_TIME = 0.6
SCAN_HOLD_TIME = 0.35

# Simulation loop
DT = 0.02
FPS = int(1.0 / DT)
