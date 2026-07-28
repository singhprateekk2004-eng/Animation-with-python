import turtle

screen = turtle.Screen()
screen.bgcolor("black")

pen = turtle.Turtle()
pen.speed(0)
pen.pensize(2)

colors = ["red", "orange", "yellow", "green", "blue", "purple"]

for i in range(360):
    pen.pencolor(colors[i % 6])
    pen.forward(i)
    pen.left(59)