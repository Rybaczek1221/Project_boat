# Mechanical 3D Print Project

This folder contains conceptual OpenSCAD models for the autonomous boat hardware.
Models are simple, parametric, and intended for student engineering documentation.

## Files

- boat_hull.scad: conceptual hull body.
- electronics_mount.scad: PCB/electronics tray.
- motor_mount.scad: motor bracket.
- rudder_mount.scad: rudder shaft support.
- battery_holder.scad: battery pocket.
- servo_mount.scad: servo bracket.
- lid_cover.scad: electronics compartment cover.
- assembly_preview.py: STL assembly preview viewer.

## OpenSCAD usage

1. Open any .scad file in OpenSCAD.
2. Edit parameters at the top:
   - length
   - width
   - height
   - wall_thickness
   - hole_diameter
   - mount_spacing
3. Press F6 for final render.
4. Export STL: File -> Export -> Export as STL.

## Recommended print materials

- PETG: hull, motor mount, rudder mount, lid cover.
- PLA: quick prototypes and non-critical indoor test parts.

## Suggested print settings (starting point)

- nozzle: 0.4 mm
- layer: 0.2 mm
- walls: 3 to 4
- infill: 35% to 50% for mounts

## Assembly preview

The viewer loads STL files from:

- mechanical_3d_print/stl/

Expected names:

- boat_hull.stl
- electronics_mount.stl
- motor_mount.stl
- rudder_mount.stl
- battery_holder.stl
- servo_mount.stl
- lid_cover.stl

Install dependencies:

```bash
pip install trimesh "pyglet<2"
```

If your scene uses smooth shaded meshes and throws scipy-related errors, install:

```bash
pip install scipy
```

Run:

```bash
python assembly_preview.py
```

## What this model represents

- a realistic conceptual architecture for manufacturing preparation,
- mounting strategy for core components,
- parametric baseline before detailed CAD iteration.

## Limitations

- Not a hydrodynamic-optimized naval hull design.
- Not finite-element validated.
- Requires final dimension tuning against real purchased parts.
