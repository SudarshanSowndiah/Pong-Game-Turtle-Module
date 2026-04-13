from turtle import Screen
from paddle import Paddle
from ball import Ball
from scoreboard import Scoreboard
import time


screen = Screen()
screen.setup(width=800, height=600)
screen.bgcolor("black")
screen.title("The Pong Game")
screen.tracer(0)

rightPaddle = Paddle((350, 0))
leftPaddle = Paddle((-350, 0))
ball = Ball()
scoreboard = Scoreboard()

screen.listen()

screen.onkey(key="Up", fun=rightPaddle.goUp)
screen.onkey(key="Down", fun=rightPaddle.goDown)

screen.onkey(key="w", fun=leftPaddle.goUp)
screen.onkey(key="s", fun=leftPaddle.goDown)

is_game_on = True

while is_game_on:  
    time.sleep(ball.move_speed)
    screen.update()
    ball.move()

    # Detect collision with walls
    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.bounce_y()

    # Detect collison woth paddles 
    if (ball.distance(rightPaddle) < 50 and ball.xcor() > 320) or (ball.distance(leftPaddle) < 50 and ball.xcor() < -320):
        ball.bounce_x()

    # Detect the ball missing the right paddle
    if ball.xcor() > 380:
        scoreboard.increase_left_score()
        ball.reset_position()
    
    # Detect the ball missing the left paddle
    if ball.xcor() < -380:
        scoreboard.increase_right_score()
        ball.reset_position()


screen.exitonclick()