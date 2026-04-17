"""
Environment setup: water, boundaries, obstacles and obstacle management.
"""

import random
from vpython import box, vector

import config


class Environment:
    def __init__(self):
        self.min_x = -config.WATER_SIZE_X * 0.5 + config.AREA_MARGIN
        self.max_x = config.WATER_SIZE_X * 0.5 - config.AREA_MARGIN
        self.min_z = -config.WATER_SIZE_Z * 0.5 + config.AREA_MARGIN
        self.max_z = config.WATER_SIZE_Z * 0.5 - config.AREA_MARGIN

        self.water = box(
            pos=vector(0.0, config.WATER_Y, 0.0),
            size=vector(config.WATER_SIZE_X, config.WATER_THICKNESS, config.WATER_SIZE_Z),
            color=config.WATER_COLOR,
            opacity=0.7,
        )

        self.boundaries = self._build_boundaries()
        self.obstacles = []
        for item in config.INITIAL_OBSTACLES:
            self._create_obstacle(item["pos"], item["size"])

    def _build_boundaries(self):
        cx = (self.min_x + self.max_x) * 0.5
        cz = (self.min_z + self.max_z) * 0.5
        sx = self.max_x - self.min_x
        sz = self.max_z - self.min_z
        h = config.BOUNDARY_HEIGHT
        t = config.BOUNDARY_THICKNESS

        return [
            box(pos=vector(cx, h * 0.5, self.max_z), size=vector(sx + t, h, t), color=config.BOUNDARY_COLOR, opacity=0.45),
            box(pos=vector(cx, h * 0.5, self.min_z), size=vector(sx + t, h, t), color=config.BOUNDARY_COLOR, opacity=0.45),
            box(pos=vector(self.max_x, h * 0.5, cz), size=vector(t, h, sz + t), color=config.BOUNDARY_COLOR, opacity=0.45),
            box(pos=vector(self.min_x, h * 0.5, cz), size=vector(t, h, sz + t), color=config.BOUNDARY_COLOR, opacity=0.45),
        ]

    def _create_obstacle(self, pos, size):
        obs = box(pos=pos, size=size, color=config.OBSTACLE_COLOR)
        self.obstacles.append(obs)
        return obs

    def add_random_obstacle(self):
        size = vector(random.uniform(4.0, 7.0), config.OBSTACLE_HEIGHT, random.uniform(4.0, 7.0))
        pos = vector(
            random.uniform(self.min_x + 8.0, self.max_x - 8.0),
            config.OBSTACLE_HEIGHT * 0.5,
            random.uniform(self.min_z + 8.0, self.max_z - 8.0),
        )
        return self._create_obstacle(pos, size)

    def remove_last_obstacle(self):
        if not self.obstacles:
            return False
        obs = self.obstacles.pop()
        obs.visible = False
        return True

    def is_inside_bounds(self, point):
        return self.min_x <= point.x <= self.max_x and self.min_z <= point.z <= self.max_z

    def is_inside_obstacle(self, point):
        for obs in self.obstacles:
            min_x = obs.pos.x - obs.size.x * 0.5
            max_x = obs.pos.x + obs.size.x * 0.5
            min_z = obs.pos.z - obs.size.z * 0.5
            max_z = obs.pos.z + obs.size.z * 0.5
            if min_x <= point.x <= max_x and min_z <= point.z <= max_z:
                return True
        return False

    def is_blocked(self, point):
        return (not self.is_inside_bounds(point)) or self.is_inside_obstacle(point)

    def clamp_to_area(self, point, margin=0.8):
        x = min(max(point.x, self.min_x + margin), self.max_x - margin)
        z = min(max(point.z, self.min_z + margin), self.max_z - margin)
        return vector(x, point.y, z)

    def distance_in_direction(self, origin, direction, max_range, step):
        distance = 0.0
        unit_dir = direction.norm()
        while distance <= max_range:
            sample = origin + unit_dir * distance
            if self.is_blocked(sample):
                return distance
            distance += step
        return max_range
