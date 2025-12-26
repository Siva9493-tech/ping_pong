from turtle import Turtle,Screen

class Paddle(Turtle):
    def __init__(self,position):
        super().__init__()
        self.shape("square")
        self.penup()
        self.shapesize(5, 1)
        self.color("white")
        self.setposition(position)

    def move_up(self):
        y_cor = self.ycor() + 15
        self.setpos(self.xcor(), y_cor)

    def move_down(self):
        y_cor = self.ycor()-15
        self.setpos(self.xcor(), y_cor)

