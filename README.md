# Kaboli's Space Invasion

A classic arcade-style 2D space shooter built with Python and Pygame. Pilot your spacecraft across the bottom of the screen, dodge descending enemy waves, and shoot them down before they breach your defenses!

## Gameplay & Mechanics
- **Endless Wave Defense:** Battle against 8 active enemies simultaneously; destroyed enemies respawn at random coordinates to keep the action going.
- **Dynamic Enemy Movement:** Enemies patrol horizontally across an 800×600 arena, dropping closer to your spacecraft each time they hit a screen boundary.
- **Single-Shot Precision:** Fire one laser bolt at a time—missed shots must clear the screen before you can fire again.
- **Score Tracking & Game Over:** Earn **1 point** per enemy destroyed. If any enemy descends past `y = 500`, the game ends with a **GAME OVER** screen.
- **Audio & Visuals:** Includes looping background music, laser shot and impact sound effects, custom spacecraft/enemy sprites, and a space backdrop.

## Controls

| Key | Action |
| :--- | :--- |
| **Left Arrow (`←`)** | Move spacecraft left |
| **Right Arrow (`→`)** | Move spacecraft right |
| **Spacebar** | Fire bullet |

## Project Structure
```text
Basic-space-inversion-game/
├── assets/
│   ├── Background.jpg
│   ├── background_music.mp3
│   ├── bullet.png
│   ├── enemy.png
│   ├── punch.mp3
│   ├── shot.mp3
│   ├── spacecraft.png
│   └── spaceship.png
├── main.py
├── gaming.py
└── README.md
```

## Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd Basic-space-inversion-game
   ```

2. **Install Pygame:**
   ```bash
   pip install pygame
   ```

3. **Run the game:**
   ```bash
   python main.py
   ```
