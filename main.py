from turtle import Turtle, Screen
from paddle import Paddle
from ball import Ball
import time
from scoreboard import Scoreboard

screen=Screen()
screen.bgcolor("black")
screen.title("PINGPONG")
screen.setup(width=800,height=600)
screen.listen()

screen.tracer(0)

r_paddle=Paddle((350,0))
l_paddle=Paddle((-350,0))
ball=Ball()
score=Scoreboard()





screen.onkey(r_paddle.move_up,"Up")
screen.onkey(r_paddle.move_down,"Down")

screen.onkey(l_paddle.move_up,"w")
screen.onkey(l_paddle.move_down,"s")

game_is_on=True
while game_is_on:
    time.sleep(ball.move_speed)
    screen.update()
    ball.move_ball()
    if ball.ycor()>270 or ball.ycor()<-270:
        ball.make_bounce_y()
    if ball.distance(r_paddle)<50 and ball.xcor()>320 or ball.distance(l_paddle)<50 and ball.xcor()<-320:
        ball.make_bounce_x()


    if ball.xcor()>390:
        ball.re_ball()
        score.l_pad()

    if ball.xcor() < -390:
        ball.re_ball()
        score.r_pad()


screen.exitonclick()