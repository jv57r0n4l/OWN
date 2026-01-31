from turtle import *

goto(-150, 0)
pensize(5)
color("green")
bgcolor("black")
speed(1)

begin_fill()
points=1
while points < 5:
    forward(450)
    left(145)
    points +=1

end_fill()
hideturtle()
done()    