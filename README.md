# SlitherX - Snake Game

A classic snake game built with Python's `turtle` graphics library. Control a growing snake to eat food while avoiding collisions with walls and your own tail.

## Features

- **Simple Controls** - Use arrow keys to navigate the snake
- **Progressive Difficulty** - Snake grows longer with each food eaten
- **Score Tracking** - Real-time score display
- **Collision Detection** - Game ends when hitting walls or the snake's own body
- **Smooth Gameplay** - 100ms game tick for responsive controls

## Game Mechanics

- The snake starts with 3 segments and moves continuously across the screen
- **Eating Food** - When the snake's head touches blue food, it grows by one segment and your score increases
- **Wall Collision** - Game ends if the snake hits any boundary (±280 on x and y axes)
- **Self Collision** - Game ends if the snake's head touches any part of its body
- **Food Spawning** - New food appears at random coordinates after being eaten

## How to Run

### Requirements
- Python 3.x
- `turtle` module (included in standard Python installation)

### Installation
```bash
# Clone the repository (if applicable) or navigate to the project directory
cd snake_game

# Run the game
python main.py
```

## Controls

| Key | Action |
|-----|--------|
| ⬆️ Up Arrow | Move snake up |
| ⬇️ Down Arrow | Move snake down |
| ⬅️ Left Arrow | Move snake left |
| ➡️ Right Arrow | Move snake right |
| Click on window | Exit game when "Game over" is displayed |

## Project Structure

```
snake_game/
├── main.py          # Main game loop and collision detection
├── snake.py         # Snake class - handles movement and growth
├── food.py          # Food class - spawns and repositions food
├── scoreboard.py    # Scoreboard class - tracks and displays score
└── README.md        # Project documentation
```

## Class Overview

### Snake
- Manages the snake's body segments and movement
- Prevents reversing into itself
- Handles growth when food is eaten
- Controls direction changes via arrow keys

### Food
- Spawns randomly within game boundaries
- Repositions when eaten

### Scoreboard
- Displays current score at the top of the screen
- Shows "Game over" message when game ends
- Updates score with each food eaten

## Game Over Conditions

- Snake hits a wall (x > 280, x < -280, y > 280, or y < -280)
- Snake collides with its own body

## Future Enhancements

Potential improvements for future versions:
- Speed increase as score increases
- High score tracking
- Pause/Resume functionality
- Different game modes
- Sound effects

## License

This project is open source and available for educational purposes.
