import turtle # Allows us to use turtles

def draw_zig_zag(w:turtle.Screen, t:turtle.Turtle):
    print("drawing zig zag")
    # These variables might be helpful for you
    left = -1 * w.canvwidth//2
    right = w.canvheight //2
    t.up() #lift the pen
    t.goto(left , right)
    t.setheading(0) #East (right)
    t.down() #set the pen back down
    for f in range(11):
        t.forward(400)
        t.right(90) 
        t.forward(10)
        t.right(90)
        t.forward(400)
        t.left(90)
        t.forward(10)
        t.left(90)
    
    t.forward(400)

def draw_zz_down_and_up(w:turtle.Screen, t:turtle.Turtle):
    left = -1 * w.canvwidth//2
    right = w.canvheight //2
    t.up()
    t.goto(left , right)
    t.down()
    for f in range(12):
        t.forward(200)
        t.right(90) 
        t.forward(10)
        t.right(90)
        t.forward(200)
        t.left(90)
        t.forward(10)
        t.left(90)

    t.forward(400)

    for f in range(12):
        t.forward(200)
        t.left(90) 
        t.forward(10)
        t.left(90)
        t.forward(200)
        t.right(90)
        t.forward(10)
        t.right(90)
    t.forward(200)

def draw_decreasing_spiral(w:turtle.Screen, t:turtle.Turtle):
    left = -1 * w.canvwidth//2
    right = w.canvheight //2
    t.up()
    t.goto(left , right)
    t.down()
    x = 400
    t.forward(x)
    for f in range(40):
        t.right(90)
        t.forward(x)
        x = x - 10


def draw_spiral_in_and_out(w:turtle.Screen, t:turtle.Turtle):
    left = -1 * w.canvwidth//2
    right = w.canvheight //2
    t.up()
    t.goto(left , right)
    t.down()
    x = 400
    draw_decreasing_spiral(w, t)

    t.left(90)
    t.forward(10)
    t.left(90)
    x = 10
    t.forward(x+10)
    t.left(90)
    t.forward(x)
    x = 30
    t.forward(x)
    x = 40

    for f in range(37):
        x = x + 10
        t.left(90)
        t.forward(x)

    t.left(90)
        
w = turtle.Screen() # Creates a playground for turtles
w.bgcolor("aqua")
t = turtle.Turtle() # Create a turtle, assign to alex
t.speed(0)

# use the following methods one at a time :)
draw_zig_zag(w,t)
#draw_zz_down_and_up(w,t)
#draw_decreasing_spiral(w,t)
#draw_spiral_in_and_out(w,t)

w.mainloop() # Wait for user to close window