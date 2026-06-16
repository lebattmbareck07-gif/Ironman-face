from coordinates import *
from settings import turtle, done

def draw_shape(the_start, coordinate):
    turtle.penup()
    turtle.color("yellow2")
    turtle.goto(the_start)
    turtle.pendown()
    turtle.begin_fill()
    for line in range(len(coordinate)):
        x, y=coordinate[line]
        turtle.goto(x, y)
    turtle.end_fill()

def draw_eye(coordinate_eye,start_eye):
    turtle.penup()
    turtle.color("white")
    turtle.goto(start_eye)
    turtle.pendown()
    turtle.begin_fill()
    for line in range(len(coordinate_eye)):
        x, y=coordinate_eye[line]
        turtle.goto(x, y)
    turtle.end_fill()
