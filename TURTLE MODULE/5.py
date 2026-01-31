from turtle import *

pensize(4)
speed(5)
bgcolor("black")
color("greenyellow")

for i in range(8):
    left(45)
    for i in range(8):
        forward(100)
        left(45)

hideturtle()
done()    