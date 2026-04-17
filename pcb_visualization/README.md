# PCB 3D Visualization

This folder contains a conceptual 3D PCB viewer for the autonomous boat project.
The model is educational and demonstration-focused, not a full CAD PCB design.

## Files

- pcb_viewer.py: main viewer app with camera controls.
- board_model.py: board and component assembly logic.
- components.py: simplified component primitives.
- config.py: dimensions, colors, and component list.

## Requirements

- Python 3.10+
- VPython

Install dependency:

```bash
pip install vpython
```

## Run

From this folder:

```bash
python pcb_viewer.py
```

## What the model shows

- PCB plate as a 3D rectangular board.
- Simplified components:
  - STM32 MCU block
  - motor driver
  - voltage regulator
  - capacitors
  - power connector
  - programming connector
  - signal headers
- Component labels as text.
- Camera presets:
  - key 1: 3D view
  - key 2: top view
  - key 3: side view

## Limitations

- Not a manufacturing PCB CAD layout.
- No exact footprints or pin electrical routing.
- Dimensions are conceptual for presentation.
