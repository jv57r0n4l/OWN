from turtle import *

speed(0)
bgcolor("black")
pensize(4)

for i in range (72):
    for i in range (4):
        for colors in ["green", "yellow", "red", "blue"]:
            color(colors)
            forward(250)
            left(90)
    left(35)

hideturtle()
done()    