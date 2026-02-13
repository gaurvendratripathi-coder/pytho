import turtle
import colorsys

screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Colorful Turtle Spiral")
t = turtle.Turtle()
t.speed(0)  
turtle.colormode(255)

def rainbow_colors(n):
    colors = []
    for i in range(n):
        hue = i/n
        color = colorsys.hsv_to_rgb(hue, 1, 1)
        colors.append((int(color[0]*255), int(color[1]*255), int(color[2]*255)))
    return colors

colors = rainbow_colors(36)


for i in range(360):
    t.pencolor(colors[i % 36])
    t.width(i//100 + 1)
    t.forward(i * 2)
    t.right(59)  

turtle.done()