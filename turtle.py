import turtle
import time

screen = turtle.Screen()
screen.title("Moving Ball Animation")
screen.bgcolor("black")

ball = turtle.Turtle()
ball.shape("circle")
ball.color("cyan")
ball.penup()
ball.speed(0)

x = -300

while True:
    ball.goto(x, 0)
    x += 5

    if x > 300:
        x = -300

    screen.update()
    time.sleep(0.01)