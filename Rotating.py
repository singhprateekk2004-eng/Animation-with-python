import turtle

screen = turtle.Screen()
screen.bgcolor("black")

square = turtle.Turtle()
square.color("lime")
square.pensize(3)
square.speed(0)

while True:
    square.clear()

    for i in range(4):
        square.forward(100)
        square.left(90)

    square.right(5)