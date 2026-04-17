"""
Reusable primitives for conceptual PCB components.
"""

from vpython import box, cylinder, vector, label, color

import config


def create_box_component(name, pos, size, comp_color):
    shape = box(pos=pos, size=size, color=comp_color)
    create_label(name, pos + vector(0, size.y * 1.2, 0))
    return [shape]


def create_cylinder_component(name, pos, radius, height, comp_color):
    # VPython cylinder axis starts from base point.
    base = pos - vector(0, height * 0.5, 0)
    shape = cylinder(pos=base, axis=vector(0, height, 0), radius=radius, color=comp_color)
    create_label(name, pos + vector(0, height * 0.8, 0))
    return [shape]


def create_pin_header(name, pos, size, pins, comp_color):
    shapes = []
    body = box(pos=pos, size=size, color=comp_color)
    shapes.append(body)

    pin_pitch = size.x / max(pins, 1)
    first_x = pos.x - (size.x * 0.5) + (pin_pitch * 0.5)

    for idx in range(pins):
        pin_pos = vector(first_x + idx * pin_pitch, pos.y + size.y * 0.55, pos.z)
        pin = cylinder(pos=pin_pos, axis=vector(0, 1.2, 0), radius=0.35, color=color.yellow)
        shapes.append(pin)

    create_label(name, pos + vector(0, size.y * 1.4, 0))
    return shapes


def create_label(text, pos):
    return label(
        pos=pos,
        text=text,
        xoffset=0,
        yoffset=0,
        space=20,
        height=config.TEXT_HEIGHT,
        border=4,
        color=config.LABEL_COLOR,
        box=False,
        opacity=0.0,
    )
