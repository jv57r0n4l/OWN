from turtle import *
bgcolor("black")
pensize(3)
speed(1)
color("green")

penup()
goto(-250, -1)
fillcolor("green")
begin_fill()
pendown()

for i in range (2):
    forward(350)
    left(120)

end_fill()   
hideturtle() 
done()