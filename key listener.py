import turtle


# These four functions are our "event handlers."
def h1():
    tess.forward(30)

def h2():
    tess.left(45)

def h3():
    tess.right()

def h4():
    wn.bye() # close the turtle window

# These lines "wire up" keypresses to the handlers we've defined.
wn.onkey(h1, "Up") # the keys in string format
wn.onkey(h2, "Left")
wn.onkey(h3, "Right")
wn.onkey(h4, "q")

wn.listen() # turn on key listener.
wn.mainloop()