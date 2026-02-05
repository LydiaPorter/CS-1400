import turtle

turtle.setup(400,500)                # Determine the window size
wn = turtle.Screen()                 # Get a reference to the window
wn.title("Handling keypresses!")     # Change the window title
wn.bgcolor("lightgreen")             # Set the background color
tess = turtle.Turtle()               # Create our favorite turtle
pen_size = 1

# The next four functions are our "event handlers".
def h1():
   tess.forward(30)

def h2():
   tess.left(45)

def h3():
   tess.right(45)

def h4():
   tess.color("red")

def h5():
   tess.color("green")

def h6():
   tess.color("blue")

def h7():
  global pen_size
  if pen_size > 20:
     pen_size = 20
  else:
     pen_size = pen_size + 1
  tess.pensize(pen_size)
  print(pen_size)

def nothing():
   print(pen_size)

def h8():
   global pen_size
   if pen_size <= 1:
      pen_size = 1
   else:
      pen_size = pen_size - 1
   tess.pensize(pen_size)
   print(pen_size)

def h():
    wn.bye()                        # Close down the turtle window

# These lines "wire up" keypresses to the handlers we've defined.
wn.onkey(h1, "Up")
wn.onkey(h2, "Left")
wn.onkey(h3, "Right")
wn.onkey(h4, "r")
wn.onkey(h5, "g")
wn.onkey(h6, "b")

wn.onkey(h7, "+")
wn.onkey(nothing, "Shift_L")
wn.onkey(nothing, "Shift_R")
wn.onkey(h8, "-")

wn.onkey(h, "q")

# Now we need to tell the window to start listening for events.
# If any of the keys that we're monitoring is pressed, its
# handler will be called.
wn.listen()
wn.mainloop()