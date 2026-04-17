"""
Run conceptual 3D PCB viewer.

Controls:
- Key 1: 3D view
- Key 2: Top view
- Key 3: Side view
- Mouse: rotate/zoom (VPython default)
"""

from vpython import scene, rate, vector

import config
from board_model import BoardModel


def set_view_3d():
    scene.camera.pos = config.VIEW_3D_POS
    scene.camera.axis = -config.VIEW_3D_POS


def set_view_top():
    scene.camera.pos = config.VIEW_TOP_POS
    scene.camera.axis = vector(0, -config.VIEW_TOP_POS.y, 0)


def set_view_side():
    scene.camera.pos = config.VIEW_SIDE_POS
    scene.camera.axis = vector(-config.VIEW_SIDE_POS.x, -config.VIEW_SIDE_POS.y * 0.6, 0)


def on_keydown(evt):
    key = evt.key
    if key == "1":
        set_view_3d()
    elif key == "2":
        set_view_top()
    elif key == "3":
        set_view_side()


def main():
    scene.title = config.SCENE_TITLE
    scene.width = config.SCENE_WIDTH
    scene.height = config.SCENE_HEIGHT
    scene.background = config.SCENE_BACKGROUND
    scene.center = vector(0, 2.0, 0)
    scene.range = 80

    scene.append_to_caption("\nControls: [1] 3D  [2] Top  [3] Side\n")

    BoardModel()
    set_view_3d()

    scene.bind("keydown", on_keydown)

    while True:
        rate(60)


if __name__ == "__main__":
    main()
