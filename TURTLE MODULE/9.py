from turtle import *

speed(0)
bgcolor("black")
pensize(4)

for i in range (20):
    for colors in ["green", "yellow", "red", "blue","magenta", "cyan", "white"]:
        left(30)
        for x in range (4):
            color(colors)
            forward(250)
            left(90)
    left(18)   
hideturtle()
done()    