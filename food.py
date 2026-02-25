from turtle import  Turtle
import random

class Food(Turtle):
    """
    A class representing food for the snake game, inheriting from the Turtle class.

    Attributes:
        None explicitly defined. Inherits attributes from the Turtle class.

    Methods:
        __init__: Initializes the food object with specific properties such as shape, size, color, and random position.
    """

    def __init__(self):
        """
        Initializes a Food object. Sets the shape, size, color and speed of the food.
        The food is placed at a random position within the range (-200, 200) for both x and y coordinates.

        Calls:
            - self.refresh(): Updates the food's position to a new random location.
        """
        super().__init__()
        self.shape("circle")
        self.penup()
        self.shapesize(stretch_len=0.5, stretch_wid=0.5)
        self.color("blue")
        self.speed("fastest")
        self.refresh()

    def refresh(self):
        random_x = random.randint(-200, 200)
        random_y = random.randint(-200, 200)
        self.goto(random_x, random_y)