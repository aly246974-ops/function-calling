from turtle import *
turtle=Turtle()
screen=Screen()

def draw_square(length):
    for i in range(4):
        turtle.forward(length)
        turtle.right(90)

def draw_triangle(length):
    for i in range(3):    
        turtle.forward(length)
        turtle.left(360/3)
# -------For thhe first part
draw_square(length=40)
draw_triangle(length=40)
turtle.penup()
turtle.forward(60)
turtle.left(90)
turtle.forward(60)
turtle.right(90)


# for the second part
turtle.pendown()
draw_square(length=100)

draw_triangle(length=100)
turtle.penup()
turtle.forward(120)
turtle.right(90)
turtle.forward(60)
turtle.left(90)

# the third part
turtle.pendown()
draw_square(length=40)
draw_triangle(length=40)
turtle.penup()
turtle.forward(60)


input()