# TermAnimate 🌌

A low-overhead, zero-dependency Python library designed to render smooth, mathematical terminal graphics and animations using pure ANSI escape sequences. Supports True Color (24-bit RGB) mappings and runs natively on Windows, macOS, and Linux console systems.

## Features
- **SineWave:** Liquid trigonometric interference patterns with dynamic color gradient transitions.
- **MatrixRain:** Cascading streams of alphanumeric code with trail-fade parameters.
- **ParticleFountain:** Gravity-affected particle physics simulating velocity decays and hue shifts.
- **TextPulse:** Pulsing text banners centered on the screen with dynamic mathematical backdrops.
- **Console-Aware:** Automatically responds to terminal resize events gracefully.
- **Zero-Dependency:** Standard library only, no external wheels required.

## Installation
TermAnimate is bundled within the `omniscribe` package. To install it directly from PyPI:
```bash
pip install omniscribe
```

## Quick Start
To launch the interactive demo:
```bash
termanimate --demo sine
```
Or specify a duration in seconds:
```bash
termanimate --demo matrix --duration 10
```

## Programmatic API

```python
import time
import shutil
from termanimate import SineWave, MatrixRain

# Get terminal dimensions
size = shutil.get_terminal_size()
w, h = size.columns, size.lines

# Render a single frame of the moving sine wave
engine = SineWave()
frame = engine.draw(w, h)
print(frame)
```

## Technical Specs
- **Color Mapping:** Utilizes 24-bit True Color ANSI mappings `\033[38;2;R;G;Bm`.
- **Performance:** Designed to support 25+ FPS operations smoothly on local hardware.
- **Windows Integration:** Natively invokes terminal configuration hooks to process virtual terminal console codes.
