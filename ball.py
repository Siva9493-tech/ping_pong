from turtle import Turtle,Screen

import time
class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("white")
        self.penup()
        self.move_speed=0.1
        self.x_cor=10
        self.y_cor = 10

    def move_ball(self):

        new_x = self.xcor() + self.x_cor
        new_y = self.ycor() + self.y_cor
        self.goto(new_x, new_y)

    def make_bounce_y(self):
        self.y_cor *=-1
    def make_bounce_x(self):
        self.x_cor *=-1
        self.move_speed*=0.9

    def re_ball(self):
        self.goto(0,0)
        self.move_speed=0.1
        self.make_bounce_x()
