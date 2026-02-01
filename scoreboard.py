from turtle import Turtle


class ScoreBoard(Turtle):
    def __init__(self):
        super().__init__()
        self.score_1 = 0
        self.score_2 = 0
        self.penup()
        self.hideturtle()
        self.color("white")
        self.goto(0, 300)  # Center top
        self.update_scoreboard()

    def update_scoreboard(self):
        self.clear()
        self.write(f"{self.score_1}   :   {self.score_2}",
                   align="center",
                   font=("Courier", 40, "normal"))

    def increase_score(self, player):
        if player == 1:
            self.score_1 += 1
        else:
            self.score_2 += 1
        self.update_scoreboard()