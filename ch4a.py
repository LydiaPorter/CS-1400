import turtle # Allows us to use turtles
wn = turtle.Screen() # Creates a playground for turtles
wn.title("Lydia's initials")
wn.bgcolor("aliceblue")
square = turtle.Turtle()
square.color("pink")

#PART 1
letter1 = turtle.Turtle() # Create a turtle
letter2 = turtle.Turtle()
letter3 = turtle.Turtle()

letter1.color("deeppink")
letter1.pensize(20)
letter2.color("royalblue")
letter2.pensize(20)
letter2.shape("turtle")
letter3.color("darkviolet")
letter3.pensize(20)
letter3.shape("circle")

def draw_letter1 (letter1):
    letter1.right(90)
    letter1.forward(140)
    letter1.left(90)
    letter1.forward(80)

def draw_letter2 (letter2):
    letter2.penup()
    letter2.forward(220)
    letter2.right(90)
    letter2.stamp()
    letter2.forward(30)
    letter2.stamp()
    letter2.forward(30)
    letter2.stamp()
    letter2.forward(30)
    letter2.stamp()
    letter2.forward(30)
    letter2.stamp()
    letter2.forward(30)
    letter2.right(45)
    letter2.stamp()
    letter2.right(45)
    letter2.forward(30)
    letter2.stamp() #
    letter2.forward(30)
    letter2.stamp()
    letter2.right(30)
    letter2.forward(30)
    letter2.stamp()
    letter2.right(50)
    letter2.forward(30)
    letter2.stamp()

def draw_letter3(letter3):  
    letter3.penup()
    letter3.forward(300)
    letter3.stamp()
    letter3.right(90)
    letter2.stamp()
    letter3.forward(30)
    letter3.stamp()
    letter3.forward(30)
    letter3.stamp()
    letter3.forward(30)
    letter3.stamp()
    letter3.forward(30)
    letter3.stamp()
    letter3.forward(30)
    letter3.stamp()
    letter3.left(180)
    letter3.forward(150)
    letter3.right(90)
    letter3.forward(30)
    letter3.stamp()
    letter3.forward(30)
    letter3.stamp()
    letter3.right(45)
    letter3.forward(30)
    letter3.stamp()
    letter3.right(45)
    letter3.forward(30)
    letter3.stamp()
    letter3.right(45)
    letter3.forward(30)
    letter3.stamp()
    letter3.right(45)
    letter3.forward(30)
    letter3.stamp()

def draw_letters(letter1, letter2, letter3):
    draw_letter1(letter1)
    draw_letter2(letter2)
    draw_letter3(letter3)

draw_letters(letter1, letter2, letter3)


#PART 2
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
square.forward(20)
draw_squares(square)
square.left(90)
square.forward(40)
draw_squares(square)
square.left(90)
square.forward(40)
draw_squares(square)

square.penup()
square.left(90)
square.forward(40)

wn.mainloop() # Wait for user to close window