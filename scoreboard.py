from turtle import Turtle

ALIGNMENT = "center"
FONT = ('Courier', 50, 'bold')

class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()
        self.right_player_score = 0
        self.left_player_score = 0
        self.color("white")
        self.penup()
        self.goto(0, 220)
        self.hideturtle()
        self.track_score()


    def track_score(self):
        self.clear()
        self.write(f"{self.left_player_score}    {self.right_player_score}", align=ALIGNMENT, font=FONT)

    def increase_right_score(self):
        self.right_player_score += 1
        self.track_score()

    def increase_left_score(self):
        self.left_player_score += 1
        self.track_score()