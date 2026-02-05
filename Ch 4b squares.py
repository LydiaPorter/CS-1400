import turtle
wn = turtle.Screen() 
wn.title("Drawing shapes for Chapter 4b")
wn.bgcolor("powderblue")
square = turtle.Turtle()
square.color("fuchsia")

#PART 1: Squares inside each other
square.pensize(3)
def draw_20px_square(square):
    square.pendown()
    square.forward(20)
    square.left(90)
    square.forward(20)
    square.left(90)
    square.forward(20)
    square.left(90)
    square.forward(20)
    square.penup()

def draw_40px_square(square):
    square.left(90)
    square.forward(40)
    square.left(90)
    square.forward(40)
    square.left(90)
    square.forward(40)
    square.left(90)
    square.forward(40)
    square.penup()

def draw_60px_square(square):
    square.left(90)
    square.forward(60)
    square.left(90)
    square.forward(60)
    square.left(90)
    square.forward(60)
    square.left(90)
    square.forward(60)
    square.penup()

def draw_80px_square(square):
    square.left(90)
    square.forward(80)
    square.left(90)
    square.forward(80)
    square.left(90)
    square.forward(80)
    square.left(90)
    square.forward(80)
    square.penup()

def draw_100px_square(square):
    square.left(90)
    square.forward(100)
    square.left(90)
    square.forward(100)
    square.left(90)
    square.forward(100)
    square.left(90)
    square.forward(100)
    square.penup()

#prepare to draw the next square
def in_between_squares():
    square.forward(10)
    square.right(90)
    square.forward(10)
    square.left(90)
    square.pendown()

draw_20px_square(square)
in_between_squares()

draw_40px_square(square)
in_between_squares()

draw_60px_square(square)
in_between_squares()

draw_80px_square(square)
in_between_squares()

draw_100px_square(square)

wn.mainloop()