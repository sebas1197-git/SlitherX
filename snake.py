from turtle import Turtle
from typing import List
import time

STARTING_POSITIONS = [(0,0), (-20, 0), (-40, 0)]
MOVE_DISTANCE = 20
UP = 90
DOWN = 270
LEFT = 180
RIGHT = 0

class Snake:

    def __init__(self):
        """
        Initializes the Snake object.

        Attributes:
        - self.segments (List[Turtle]): A list to store the segments of the snake, where each segment is a `Turtle` object.

        Methods:
        - Calls `self.create_snake()` to create the initial snake structure.
        """
        self.segments: List[Turtle] = []
        self.create_snake()
        self.head = self.segments[0]

    def create_snake(self):
        """
        Creates the initial snake by adding segments to the `self.segments` list.
        Each segment represented as a `Turtle` object with the shape of a square.
        The segments positioned based on the `STARTING_POSITIONS` list.

        Steps:
        — For each position in `STARTING_POSITIONS`, create a new `Turtle` object.
        — Set the color of the segment to white.
        — Lift the pen to prevent drawing lines.
        — Move the segment to the specified position.
        — Append the segment to the `self.segments` list.
        """
        for position in STARTING_POSITIONS:
            self.add_segment(position)


    def add_segment(self, position):
        new_segment = Turtle("square")
        new_segment.color("white")
        new_segment.penup()
        new_segment.goto(position)
        self.segments.append(new_segment)

    def extend(self):
        # add a new segment to the snake
        self.add_segment(self.segments[-1].position())

    def move(self):
        """
        Moves the snake by updating the positions of its segments.

        The movement is achieved by:
        — Iterating through the segments of the snake in reverse order (from tail to head, excluding the head).
        — Setting each segment's position to the position of the segment in front of it.
        — Moving the head of the snake forward by a fixed distance (20 units).

        This creates the effect of the snake slithering forward.
        """
        for seg_num in range(len(self.segments) -1, 0, -1):
            new_x = self.segments[seg_num - 1].xcor()
            new_y = self.segments[seg_num - 1].ycor()
            self.segments[seg_num].goto(new_x, new_y)

        self.head.forward(MOVE_DISTANCE)

    def up(self):
        """
        Changes the direction of the snake to upward (90 degrees).

        This method ensures that the snake cannot reverse direction directly.
        If the current heading of the snake is not downward (270 degrees),
        the heading is updated to upward (90 degrees).
        """
        if not self.head.heading() == DOWN:
            self.head.setheading(UP)

    def down(self):
        """
        Changes the direction of the snake to downward (270 degrees).

        This method ensures that the snake cannot reverse direction directly.
        If the current heading of the snake is not upward (90 degrees),
        the heading is updated to downward (270 degrees).
        """
        if not self.head.heading() == UP:
            self.head.setheading(DOWN)

    def left(self):
        """
        Changes the direction of the snake to leftward (180 degrees).

        This method ensures that the snake cannot reverse direction directly.
        If the current heading of the snake is not rightward (0 degrees),
        the heading is updated to leftward (180 degrees).
        """
        if not self.head.heading() == RIGHT:
            self.head.setheading(LEFT)

    def right(self):
        """
        Changes the direction of the snake to rightward (0 degrees).

        This method ensures that the snake cannot reverse direction directly.
        If the current heading of the snake is not leftward (180 degrees),
        the heading is updated to rightward (0 degrees).
        """
        if not self.head.heading() == LEFT:
            self.head.setheading(RIGHT)

    def hide(self):
        """
        Hides all snake segments from the screen and clears the segments list.

        This is used during collision events to temporarily remove the snake
        from view before resetting it to the starting position.
        """
        for segment in self.segments:
            segment.hideturtle()
        self.segments.clear()

    def reset(self):
        """
        Resets the snake to its starting position and direction.

        Recreates the snake with its initial three segments at the starting positions.
        The snake's heading is reset to rightward (0 degrees). This method should be called
        after hide() to clear old segments before creating new ones.
        """
        self.create_snake()
        self.head = self.segments[0]
        self.head.setheading(RIGHT)