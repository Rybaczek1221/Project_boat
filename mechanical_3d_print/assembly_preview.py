"""
Simple STL assembly preview for the autonomous boat concept.

This viewer tries to load STL files from ./stl and shows them in one scene.
If a model file is missing, it is skipped with a console message.
"""

from pathlib import Path

import trimesh


BASE_DIR = Path(__file__).resolve().parent
STL_DIR = BASE_DIR / "stl"

# Expected STL files (export these from .scad models)
PARTS = [
    {"name": "Hull", "file": "boat_hull.stl", "color": [90, 140, 220, 255], "translate": [0, 0, 0]},
    {"name": "Electronics Mount", "file": "electronics_mount.stl", "color": [120, 120, 120, 255], "translate": [0, 0, 25]},
    {"name": "Motor Mount", "file": "motor_mount.stl", "color": [160, 80, 70, 255], "translate": [150, 0, 20]},
    {"name": "Rudder Mount", "file": "rudder_mount.stl", "color": [160, 90, 90, 255], "translate": [175, 0, 15]},
    {"name": "Battery Holder", "file": "battery_holder.stl", "color": [110, 110, 110, 255], "translate": [-10, 0, 30]},
    {"name": "Servo Mount", "file": "servo_mount.stl", "color": [180, 150, 90, 255], "translate": [120, 0, 25]},
    {"name": "Lid Cover", "file": "lid_cover.stl", "color": [160, 210, 240, 180], "translate": [0, 0, 60]},
]

# Concept placeholders for non-printed parts
NON_PRINTED = [
    {"name": "PCB", "size": [90, 60, 1.6], "color": [20, 120, 70, 255], "translate": [0, 0, 38]},
    {"name": "Battery", "size": [72, 38, 20], "color": [40, 40, 40, 255], "translate": [-10, 0, 40]},
    {"name": "Servo", "size": [23, 13, 24], "color": [60, 60, 120, 255], "translate": [120, 0, 38]},
    {"name": "Motor", "size": [30, 30, 45], "color": [80, 80, 80, 255], "translate": [155, 0, 40]},
]


def load_mesh(path):
    mesh = trimesh.load(path, force="mesh")
    if mesh.is_empty:
        return None
    return mesh


def translated(mesh, offset):
    mesh = mesh.copy()
    mesh.apply_translation(offset)
    return mesh


def add_part_mesh(scene, item):
    path = STL_DIR / item["file"]
    if not path.exists():
        print(f"[WARN] Missing STL: {path.name}")
        return

    mesh = load_mesh(path)
    if mesh is None:
        print(f"[WARN] Could not load STL: {path.name}")
        return

    mesh = translated(mesh, item["translate"])
    mesh.visual.face_colors = item["color"]
    scene.add_geometry(mesh, geom_name=item["name"])


def add_placeholder_box(scene, item):
    box_mesh = trimesh.creation.box(extents=item["size"])
    box_mesh.apply_translation(item["translate"])
    box_mesh.visual.face_colors = item["color"]
    scene.add_geometry(box_mesh, geom_name=item["name"])


def main():
    scene = trimesh.Scene()

    for item in PARTS:
        add_part_mesh(scene, item)

    for item in NON_PRINTED:
        add_placeholder_box(scene, item)

    print("Opening 3D assembly preview window...")
    print("Tip: put exported STL files into mechanical_3d_print/stl")
    scene.show(smooth=False)


if __name__ == "__main__":
    main()
