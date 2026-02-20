# Spider Web Simulation

An interactive spider web physics simulation built with **Pygame**. Features real-time Verlet integration, spring-damper physics, tearable threads, and mouse interaction — all in ~60 lines of Python.

![Python](https://img.shields.io/badge/Python-3.7+-blue?logo=python&logoColor=white)
![Pygame](https://img.shields.io/badge/Pygame-2.0+-green?logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-yellow)

## Features

- **Realistic physics** — Verlet integration with spring constraints for natural web behavior
- **Interactive** — Grab and drag the web with your mouse
- **Tearable threads** — Right-click to cut strands and watch the web react
- **Fullscreen** — Renders at your native resolution
- **Lightweight** — Single file, no heavy dependencies

## Controls

| Input | Action |
|-------|--------|
| **Left-click + drag** | Grab and pull the web |
| **Right-click** | Tear / cut threads |
| **ESC** | Exit |

## Getting Started

### Prerequisites

- Python 3.7+
- Pygame

### Installation

```bash
# Clone the repo
git clone https://github.com/maazkhalil/spider-web.git
cd spider-web

# Install pygame
pip install pygame

# Run the simulation
python cloth.py
```

## How It Works

The simulation uses a particle-spring system:

1. **Particles** are arranged in a radial pattern (32 spokes x 25 rings) forming a spider web
2. **Springs** connect adjacent particles both radially (spokes) and concentrically (rings)
3. **Verlet integration** updates particle positions each frame for stable, realistic motion
4. **Constraint solving** iterates 6 times per frame to maintain spring rest lengths
5. **Tearing** occurs when a spring stretches beyond 3x its rest length or is right-clicked

## License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.
