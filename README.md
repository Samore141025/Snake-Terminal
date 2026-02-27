# 🎮 SNAKE PRO: OPERATOR EDITION

[![Version](https://img.shields.io/badge/version-1.1.0-blue.svg)](https://github.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python](https://img.shields.io/badge/python-3.8%2B-green.svg)](https://www.python.org/)

A high-fidelity, professional terminal snake experience built with Python and `curses`. Optimized for a premium terminal-gaming feel with dynamic animations and sound feedback.

---

## 🚀 CORE FEATURES
- **✨ Dynamic Visuals**: Smooth frame-based menu animations and screen-flash events.
- **🔊 Sound FX**: Real-time audio feedback for mission events (Windows only).
- **🕹️ Interactive Menu**: Arrow-key driven navigation with high-score integration.
- **📊 Progression Logic**: Leveling system that scales baseline difficulty over time.
- **⚡ Power-Up System**: Collect Security Bypasses (Lightning Bolts) to trigger Slow-Motion.
- **🛡️ Real-Game Physics**: Fatal wall and self-collision mechanics.

---

## 🕹 HOW TO OPERATE

### 1. Installation
Ensure you have Python installed. Windows operators must install terminal support:
```bash
pip install windows-curses
```

### 2. Launch System
```bash
python snake_pro.py
```

### 3. Mission Rules
| Event | Result |
| :--- | :--- |
| **Wall Contact** | 🛑 CRITICAL FAILURE |
| **Self Contact** | 🛑 CRITICAL FAILURE |
| **Code Segment ()** | ✅ GROWTH + 10 pts |
| **Security Bypass (⚡)** | ⚡ SLOW-MO + 5 pts |

---

## ⌨️ OPERATOR CONTROLS
- **ARROW KEYS**: Movement & Menu Navigation
- **ENTER**: Confirm Menu Selection
- **SPACE / P**: Pause System
- **ESC**: Quit to Main Frame / Exit Terminal

---

## 🏆 REPOSITORY SETTINGS
- `snake_pro.py`: Main execution kernel.
- `highscore.json`: Local persistence (generated automatically).
- `.gitignore`: Excludes local data from repository pushes.

---

*Developed for high-performance terminal environments.*
