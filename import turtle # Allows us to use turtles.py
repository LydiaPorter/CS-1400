import turtle # Allows us to use turtles
wn = turtle.Screen() # Creates a playground for turtles
wn.title("Lydia's initials")
wn.bgcolor("aliceblue")
square = turtle.Turtle()
square.color("pink")


square.pensize(8)
square.penup()
square.left(90)
square.forward(135)
def draw_squares(square):
    square.pendown()
    square.forward(20)
    square.left(90)
    square.forward(20)
    square.left(90)
    square.forward(20)
    square.left(90)
    square.forward(20)
    square.penup()

    
draw_squares(square)
