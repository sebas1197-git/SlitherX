from turtle import Turtle
import json


ALIGNMENT = "center"
FONT = ("Courier", 16, "bold")
HIGH_SCORE_FILE = "high_score.json"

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

        Sets the initial score to 0, loads the high score from file, configures the turtle's appearance,
        and positions it at the top center of the screen. Calls the print_score method to display the initial score.
        """
        super().__init__()
        self.score = 0
        self.high_score = self.load_high_score()
        self.color("white")
        self.hideturtle()
        self.penup()
        self.print_score()

    def print_score(self):
        """
        Displays the current score on the screen using a clear, bold font.
        The score is displayed at the top center of the screen with the font 'Courier', size 24, and bold style.
        """
        self.clear()
        self.goto(0, 275)
        self.write(f"Score: {self.score} High Score: {self.high_score}", False, align=ALIGNMENT, font=FONT)

    def load_high_score(self):
        """
        Loads the high score from the high_score.json file.

        Returns the stored high score value. If the file doesn't exist, creates it with
        a default value of 0 and returns 0.
        """
        try:
            with open(HIGH_SCORE_FILE, "r") as f:
                data = json.load(f)
                return data.get("high_score", 0)
        except FileNotFoundError:
            # Create the file if it doesn't exist
            with open(HIGH_SCORE_FILE, "w") as f:
                json.dump({"high_score": 0}, f)
            return 0

    def save_high_score(self):
        """
        Saves the current high score to the high_score.json file.
        """
        with open(HIGH_SCORE_FILE, "w") as f:
            json.dump({"high_score": self.high_score}, f)

    def game_over(self):
        """
        Displays the game over message and high score on the screen.

        Clears the current score display, checks if the current score beats the high score,
        updates and saves it if necessary, then displays "Game Over" and "High Score: X"
        in bold, centered format.
        """
        self.clear()
        # Check if current score beats the high score
        if self.score > self.high_score:
            self.high_score = self.score
            self.save_high_score()

        self.score = 0

        # Display game over message
        self.goto(0, 20)
        self.write("Game Over", False, align=ALIGNMENT, font=FONT)

        # Display high score
        self.goto(0, -20)
        self.write(f"High Score: {self.high_score}", False, align=ALIGNMENT, font=FONT)


    def increase_score(self):
        """
        Increases the score by 1 and updates the display on the screen.
        """
        self.score += 1
        self.print_score()



