from turtle import Turtle

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.r_score=0
        self.l_score=0
        self.penup()
        self.color("white")
        self.hideturtle()
        self.update_score()

    def update_score(self):
        self.clear()
        self.goto(-100,190)
        self.write(self.l_score, align="center", font=("Arial", 80, "bold"))
        self.goto(100, 190)
        self.write(self.r_score, align="center", font=("Arial", 80, "bold"))

    def r_pad(self):
        self.r_score +=1
        self.update_score()

    def l_pad(self):
        self.l_score += 1
        self.update_score()