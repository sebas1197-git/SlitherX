from turtle import Turtle

ALIGNMENT = "center"
FONT = ("Courier", 16, "bold")

class Scoreboard(Turtle):
    """
    A class to represent the scoreboard in the snake game, inheriting from the Turtle class.

    Attributes:
        score (int): The current score of the player.

    Methods:
        __init__: Initializes the scoreboard with default settings and displays the initial score.
        print_score: Displays the current score on the screen using a clear, bold font.
    """

    def __init__(self):
        """
        Initializes the Scoreboard object.

        Sets the initial score to 0, configures the turtle's appearance, and positions it at the top center of the screen.
        Calls the print_score method to display the initial score.
        """
        super().__init__()
        self.score = 0
        self.color("white")
        self.hideturtle()
        self.penup()
        self.goto(0, 275)
        self.print_score()

    def print_score(self):
        """
        Displays the current score on the screen using a clear, bold font.
        The score is displayed at the top center of the screen with the font 'Courier', size 24, and bold style.
        """
        self.write(f"Score: {self.score}", False, align=ALIGNMENT, font=FONT)

    def game_over(self):
        """
        Displays the game over message on the screen.

        Clears the current score display, moves to the center of the screen,
        and displays "Game over" text in bold, centered format.
        """
        self.clear()
        self.goto(0,0)
        self.write("Game over", False, align=ALIGNMENT, font=FONT)


    def increase_score(self):
        """
        Increases the score by 1 and updates the display on the screen.
        """
        self.score += 1
        self.clear()
        self.print_score()



