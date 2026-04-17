"""
Global configuration for advanced 3D autonomous boat simulation.
"""

from vpython import vector, color

# Core algorithm parameters
SAFE_DISTANCE = 10.0
MAX_SPEED = 0.25
TURN_ANGLE = 0.6       # radians
SCAN_TIME = 0.45       # seconds per scan hold
BATTERY_CAPACITY = 100.0

# Scene
SCENE_TITLE = "Advanced Autonomous Boat 3D Simulation"
SCENE_WIDTH = 1280
SCENE_HEIGHT = 760
SCENE_BACKGROUND = vector(0.9, 0.95, 1.0)

# Water and area
WATER_SIZE_X = 140
WATER_SIZE_Z = 100
WATER_Y = 0.0
WATER_THICKNESS = 0.2
WATER_COLOR = vector(0.3, 0.55, 0.92)
AREA_MARGIN = 4.0
BOUNDARY_HEIGHT = 2.2
BOUNDARY_THICKNESS = 1.0
BOUNDARY_COLOR = vector(0.2, 0.32, 0.22)

# Boat geometry
BOAT_START_POS = vector(-55.0, 0.8, 0.0)
BOAT_HULL_SIZE = vector(5.0, 1.2, 2.4)
RUDDER_SIZE = vector(0.5, 0.6, 0.12)
MOTOR_SIZE = vector(0.8, 0.8, 0.8)
SENSOR_SIZE = vector(0.6, 0.6, 0.6)
COVER_SIZE = vector(2.8, 0.35, 1.5)
TURN_SPEED_RAD = 1.8

# Boat colors by state
COLOR_FORWARD = color.green
COLOR_OBSTACLE = color.red
COLOR_SCANNING = color.yellow
COLOR_IDLE = color.blue

# Sensor visualization
SENSOR_RANGE = 24.0
SENSOR_STEP = 0.35
SENSOR_LINE_RADIUS = 0.05
SENSOR_LINE_COLOR = color.orange
SENSOR_ALERT_COLOR = color.red
SENSOR_CONE_RADIUS = 4.5
SENSOR_CONE_OPACITY = 0.18

# Obstacles
OBSTACLE_COLOR = vector(0.7, 0.22, 0.2)
OBSTACLE_HEIGHT = 2.6
INITIAL_OBSTACLES = [
    {"pos": vector(-20.0, 1.3, 0.0), "size": vector(6.0, OBSTACLE_HEIGHT, 6.0)},
    {"pos": vector(5.0, 1.3, 11.0), "size": vector(5.0, OBSTACLE_HEIGHT, 5.0)},
    {"pos": vector(20.0, 1.3, -10.0), "size": vector(7.0, OBSTACLE_HEIGHT, 5.0)},
    {"pos": vector(38.0, 1.3, 6.0), "size": vector(5.0, OBSTACLE_HEIGHT, 7.0)},
]

# Time and logging
DT = 0.02
FPS = int(1.0 / DT)
LOG_FILE = "simulation_log.csv"
