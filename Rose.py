import turtle as t
import colorsys

t.bgcolor("black")
t.speed(0)
t.pensize(2)

n = 36
colors = []
h = 0
for i in range(n):
    col = colorsys.hsv_to_rgb(0.95 - h/6, 1, 1) 
    colors.append(col)
    h += 1/n

for i in range(360):
    t.color(colors[i % n])
    t.circle(i, 120)   
    t.left(59)

t.hideturtle()
t.done()
