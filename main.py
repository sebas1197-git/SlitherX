"""
SlitherX - A Snake Game

This module implements the main game loop for a classic snake game using Python's turtle graphics.
The player controls a snake to eat food and grow while avoiding collisions with walls and the snake's own tail.

Game Features:
- Arrow key controls for snake movement
- Food spawns randomly on the screen
- Score tracking
- Collision detection for walls and self-collision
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

    # Detect collision with walls. Game ends if snake hits any boundary.
    if snake.head.xcor() > 280 or snake.head.xcor() < -280 or snake.head.ycor() > 280 or snake.head.ycor() < -280:
        game_is_on = False
        scoreboard.game_over()

    # Detect collision with tail. Game ends if snake's head touches any of its body segments.
    for segment in snake.segments[1:]:
        if snake.head.distance(segment) < 10:
            game_is_on = False
            scoreboard.game_over()

# Exit on click
screen.exitonclick()
