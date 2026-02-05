import turtle
wn = turtle.Screen() 
wn.title("Drawing shapes for Chapter 4b")
wn.bgcolor("powderblue")
star = turtle.Turtle()
star.color("fuchsia")

star.pensize(3)
star.pendown()
star.right(72)
star.forward(100)

def draw_star(star):
    star.right(144)
    star.pendown()
    star.forward(100)

draw_star(star)
draw_star(star)
draw_star(star)
draw_star(star)
star.penup()

wn.mainloop()