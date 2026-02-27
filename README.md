# Classic Terminal Snake

A production-ready, pure Python implementation of the classic Snake game running entirely in your terminal. 
It uses the `curses` library for a seamless, flicker-free rendering and non-blocking input controls.

## Features
- **Grid:** Fixed 20x20 terminal playfield out of the box.
- **Classic Gameplay:** Eat food to grow! Score +10 for each food eaten.
- **High Scores:** Persistent high score tracking (saved in `highscore.txt`).
- **Dynamic Speed:** Difficulty ramps up smoothly every 50 points.
- **Controls:** WASD or Arrow keys.
- **Compatibility:** Works on Windows, Mac, and Linux.

## Installation

### Prerequisites
- Python 3.x
- On Windows, you need the `windows-curses` module installed.

### Setup
1. Clone the repository or extract the ZIP file.
2. If on Windows, install the requirements:
   ```bash
   pip install -r requirements.txt
   ```

## How to Play

Execute the Python script in your terminal:
```bash
python snake.py
```

### Controls
- **W / Up Arrow:** Move Up
- **A / Left Arrow:** Move Left
- **S / Down Arrow:** Move Down
- **D / Right Arrow:** Move Right
- **Q:** Quit the game

## Gameplay Preview
*(Terminal-based aesthetic, sleek bordered playfield, dynamic scoring UI, and classic snake growth mechanics.)*
