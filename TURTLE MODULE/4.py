from turtle import *

penup()
goto(0, -100)
pensize(4)
bgcolor("black")
color("green")

pendown()
begin_fill()
#radius is passed
#also using shape size to program oval shape shapesize(height, width, border)
circle(300)
end_fill()

hideturtle()

done()