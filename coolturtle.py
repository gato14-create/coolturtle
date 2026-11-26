import colorsys
import turtle

screen = turtle.Screen()
screen.bgcolor("black")
screen.setup(width=700, height=700)

t = turtle.Turtle()
t.speed(0)
t.width(2)
t.hideturtle()

num_petals = 36
for i in range(num_petals):
    hue = i / num_petals
    r, g, b = colorsys.hsv_to_rgb(hue, 1.0, 1.0)
    t.pencolor(r, g, b)

    t.circle(120)
    t.left(360 / num_petals)

screen.exitonclick()