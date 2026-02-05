import turtle
wn = turtle.Screen() 
wn.title("Drawing shapes for Chapter 4b")
wn.bgcolor("powderblue")
star = turtle.Turtle()
star.color("fuchsia")

star.pensize(3)
#Move the pen to the top of the screen before drawing stars
star.penup()
star.left(90)
star.forward(250)
star.pendown()

#This function draws one side length of a star
def draw_star(star):
    star.right(144)
    star.pendown()
    star.forward(100)

#To draw one star, call the draw_star function four times.
def draw_whole_star(star):
    star.right(72)
    star.forward(100)
    draw_star(star)
    draw_star(star)
    draw_star(star)
    draw_star(star)

def in_between_stars(star):
    star.penup()
    star.right(144)
    star.forward(350)
    star.pendown()
    
draw_whole_star(star)
in_between_stars(star)

draw_whole_star(star)
in_between_stars(star)

draw_whole_star(star)
in_between_stars(star)

draw_whole_star(star)
in_between_stars(star)

draw_whole_star(star)

wn.mainloop()