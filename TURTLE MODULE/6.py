from turtle import *

speed(0)
bgcolor("black")
pensize(4)

for i in range (20):
    for colors in ["red", "magenta", "blue", "cyan", "green", "yellow", "white"]:
        color(colors)
        circle(150)
        left(10)
    i+=1    

hideturtle()
done()    