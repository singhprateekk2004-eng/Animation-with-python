import turtle

screen = turtle.Screen()
screen.setup(600, 400)
screen.bgcolor("black")
screen.tracer(0)

ball = turtle.Turtle()
ball.shape("circle")
ball.color("yellow")
ball.penup()

x = 0
y = 0
dx = 3
dy = 3

while True:
    x += dx
    y += dy

    if x > 280 or x < -280:
        dx *= -1

    if y > 180 or y < -180:
        dy *= -1

    ball.goto(x, y)

    screen.update()