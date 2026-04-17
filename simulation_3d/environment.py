"""
Environment model for the 3D autonomous boat demo.
Includes water plane, obstacles, and simple distance sampling.
"""

from vpython import box, vector

import config


class Environment:
    """Simple 3D environment with AABB obstacles on a water plane."""

    def __init__(self):
        self.min_x = -config.WATER_SIZE_X * 0.5 + config.NAV_MARGIN
        self.max_x = config.WATER_SIZE_X * 0.5 - config.NAV_MARGIN
        self.min_z = -config.WATER_SIZE_Z * 0.5 + config.NAV_MARGIN
        self.max_z = config.WATER_SIZE_Z * 0.5 - config.NAV_MARGIN

        self.water = box(
            pos=vector(0.0, config.WATER_Y, 0.0),
            size=vector(config.WATER_SIZE_X, config.WATER_THICKNESS, config.WATER_SIZE_Z),
            color=config.WATER_COLOR,
            opacity=0.65,
        )
        self.boundary_walls = self._build_boundary_walls()
        self.obstacles = self._build_obstacles()

    def _build_boundary_walls(self):
        """Create a visible closed navigation area."""
        cx = (self.min_x + self.max_x) * 0.5
        cz = (self.min_z + self.max_z) * 0.5
        width_x = self.max_x - self.min_x
        width_z = self.max_z - self.min_z
        h = config.BOUNDARY_WALL_HEIGHT
        t = config.BOUNDARY_WALL_THICKNESS

        walls = [
            box(pos=vector(cx, h * 0.5, self.max_z), size=vector(width_x + t, h, t), color=config.BOUNDARY_COLOR, opacity=0.5),
            box(pos=vector(cx, h * 0.5, self.min_z), size=vector(width_x + t, h, t), color=config.BOUNDARY_COLOR, opacity=0.5),
            box(pos=vector(self.max_x, h * 0.5, cz), size=vector(t, h, width_z + t), color=config.BOUNDARY_COLOR, opacity=0.5),
            box(pos=vector(self.min_x, h * 0.5, cz), size=vector(t, h, width_z + t), color=config.BOUNDARY_COLOR, opacity=0.5),
        ]
        return walls

    def _build_obstacles(self):
        obstacles = []
        for item in config.OBSTACLE_LIST:
            obstacle = box(pos=item["pos"], size=item["size"], color=config.OBSTACLE_COLOR)
            obstacles.append(obstacle)

        if config.ENV_MODE.upper() == "RIVER":
            for item in config.RIVER_BANKS:
                obstacle = box(pos=item["pos"], size=item["size"], color=config.BOUNDARY_COLOR, opacity=0.75)
                obstacles.append(obstacle)

            for item in config.RIVER_CHANNEL_OBSTACLES:
                obstacle = box(pos=item["pos"], size=item["size"], color=config.OBSTACLE_COLOR)
                obstacles.append(obstacle)
        return obstacles

    def is_inside_bounds(self, point):
        return self.min_x <= point.x <= self.max_x and self.min_z <= point.z <= self.max_z

    def is_inside_obstacle(self, point):
        """Check whether point is inside any axis-aligned obstacle volume."""
        for obs in self.obstacles:
            min_x = obs.pos.x - obs.size.x * 0.5
            max_x = obs.pos.x + obs.size.x * 0.5
            min_z = obs.pos.z - obs.size.z * 0.5
            max_z = obs.pos.z + obs.size.z * 0.5

            if min_x <= point.x <= max_x and min_z <= point.z <= max_z:
                return True
        return False

    def is_blocked(self, point):
        """Blocked means outside the closed area or inside an obstacle."""
        if not self.is_inside_bounds(point):
            return True
        return self.is_inside_obstacle(point)

    def clamp_to_area(self, point, margin=0.8):
        """Clamp a point to stay inside navigation area."""
        x = min(max(point.x, self.min_x + margin), self.max_x - margin)
        z = min(max(point.z, self.min_z + margin), self.max_z - margin)
        return vector(x, point.y, z)

    def distance_in_direction(self, origin, direction, max_range, step):
        """
        Return first obstacle distance in a direction using sampled points.
        If no obstacle is found, return max_range.
        """
        distance = 0.0
        unit_dir = direction.norm()

        while distance <= max_range:
            sample = origin + unit_dir * distance
            if self.is_blocked(sample):
                return distance
            distance += step

        return max_range
