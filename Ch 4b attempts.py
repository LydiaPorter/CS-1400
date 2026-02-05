import turtle
wn = turtle.Screen() 
wn.title("Drawing shapes for Chapter 4b")
wn.bgcolor("aliceblue")
square = turtle.Turtle()
square.color("pink")

square.pensize(5)
side_length: 20

def draw_20px_square(square):
    square.pendown()
    square.forward(side_length)
    square.left(90)
    square.forward(side_length)
    square.left(90)
    square.forward(side_length)
    square.left(90)
    square.forward(side_length)
    square.penup()

def draw_40px_square(square):
    square_2_length: side_length + 20
    draw_20px_square(square, square_2_length)
    
draw_20px_square(square)
square.forward(10)
square.right(90)
square.forward(10)
square.left(90)
square.pendown()
draw_40px_square(square, side_length)


wn.mainloop()