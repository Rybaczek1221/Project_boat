"""
Builds conceptual 3D PCB model with simplified components.
"""

from vpython import box, vector

import config
from components import create_box_component, create_cylinder_component, create_pin_header


class BoardModel:
    """Conceptual board with a list of simplified components."""

    def __init__(self):
        self.objects = []
        self._build_board()
        self._build_components()

    def _build_board(self):
        board = box(
            pos=vector(0, config.BOARD_THICKNESS * 0.5, 0),
            size=vector(config.BOARD_LENGTH, config.BOARD_THICKNESS, config.BOARD_WIDTH),
            color=config.BOARD_COLOR,
            opacity=0.95,
        )
        self.objects.append(board)

    def _build_components(self):
        for item in config.COMPONENTS:
            comp_type = item["type"]
            if comp_type == "box":
                self.objects.extend(
                    create_box_component(
                        name=item["name"],
                        pos=item["pos"],
                        size=item["size"],
                        comp_color=item["color"],
                    )
                )
            elif comp_type == "cylinder":
                self.objects.extend(
                    create_cylinder_component(
                        name=item["name"],
                        pos=item["pos"],
                        radius=item["radius"],
                        height=item["height"],
                        comp_color=item["color"],
                    )
                )
            elif comp_type == "header":
                self.objects.extend(
                    create_pin_header(
                        name=item["name"],
                        pos=item["pos"],
                        size=item["size"],
                        pins=item.get("pins", 2),
                        comp_color=item["color"],
                    )
                )
