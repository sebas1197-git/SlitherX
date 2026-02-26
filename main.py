"""
SlitherX - A Snake Game

This module implements the main game loop for a classic snake game using Python's turtle graphics.
The player controls a snake to eat food and grow while avoiding collisions with walls and the snake's own tail.

Game Features:
- Arrow key controls for snake movement
- Food spawns randomly on the screen
- Score tracking
- Collision detection for walls and self-collision with automatic reset
- When the snake hits a wall or itself, it pauses for 1 second to show the collision,
  then automatically resets to the center and continues playing
- Dynamic speed scaling: game speeds up as the player's score increases
"""

from turtle import Screen
from food import Food
from scoreboard import Scoreboard
from snake import Snake
import time

# Initialize the game screen
screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("SlitherX")
screen.tracer(0)

# Create game objects
snake = Snake()
food = Food()
scoreboard = Scoreboard()

# Set up keyboard controls
screen.listen()
screen.onkey(snake.up, "Up")
screen.onkey(snake.down, "Down")
screen.onkey(snake.left, "Left")
screen.onkey(snake.right, "Right")


def handle_collision():
    """
    Handles collision events when the snake hits a wall or itself.

    Execution sequence:
    1. Display game over message with current and high scores
    2. Hide the snake and food from the screen
    3. Update the display
    4. Pause for 1 second to show the collision
    5. Refresh the food and make it visible again
    6. Reset the snake to its starting position
    7. Resume normal gameplay by displaying the current score
    """
    scoreboard.game_over()
    snake.hide()
    food.hideturtle()
    screen.update()
    time.sleep(1)
    food.refresh()
    food.showturtle()
    snake.reset()
    scoreboard.print_score()

# Main game loop
game_is_on = True
while game_is_on:
    screen.update()
    # Dynamic speed: increases as score increases (capped at 0.05s minimum delay = 20 FPS max)
    game_speed = max(0.05, 0.1 - (scoreboard.score * 0.005))
    time.sleep(game_speed)
    snake.move()

    # Detect collision with food. If eaten, move food, grow snake, and increase score.
    if snake.head.distance(food) < 15:
        food.refresh()
        snake.extend()
        scoreboard.increase_score()

    # Detect collision with walls. Snake resets to center if it hits any boundary.
    if snake.head.xcor() > 280 or snake.head.xcor() < -280 or snake.head.ycor() > 280 or snake.head.ycor() < -280:
        handle_collision()

    # Detect collision with tail. Snake resets to center if it touches any of its body segments.
    for segment in snake.segments[1:]:
        if snake.head.distance(segment) < 10:
            handle_collision()
            break

# Exit on click
screen.exitonclick()
