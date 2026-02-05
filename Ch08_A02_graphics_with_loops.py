import turtle # Allows us to use turtles

def draw_zebra_stripes(w:turtle.Screen, t:turtle.Turtle):
    print("Starting zebra stripes")
    # These variables might be helpful for you
    left = -1 * w.canvwidth//2
    right = w.canvheight //2
    t.up() #lift the pen
    t.goto(left , right)
    t.setheading(270) #south (down)
    t.down() #set the pen back down

    def draw_black_stripe():
        t.color("black")
        for f in range(5):
            t.forward(100)
            t.left(90)
            t.forward(1)
            t.left(90)
            t.forward(100)
            t.right(90)
            t.forward(1)
            t.right(90)

    def draw_white_stripe():
        t.color("white")
        for f in range(5):
            t.forward(100)
            t.left(90)
            t.forward(1)
            t.left(90)
            t.forward(100)
            t.right(90)
            t.forward(1)
            t.right(90)
    

    draw_black_stripe()
    draw_white_stripe()
    draw_black_stripe()
    draw_white_stripe()
    draw_black_stripe()
    draw_white_stripe()
    draw_black_stripe()
    draw_white_stripe()
    draw_black_stripe()
    draw_white_stripe()
    

def draw_jail_bird(w:turtle.Screen, t:turtle.Turtle):
    print("Starting jail bird")
    def draw_black_stripe():
        t.color("black")
        for f in range(5):
            t.forward(100) #
            t.right(90)
            t.forward(1)
            t.right(90)
            t.forward(100)
            t.left(90)
            t.forward(1)
            t.left(90)
            
    def draw_white_stripe():
        t.color("white")
        for f in range(5):
            t.forward(100) #
            t.right(90)
            t.forward(1)
            t.right(90)
            t.forward(100)
            t.left(90)
            t.forward(1)
            t.left(90)
    

    draw_black_stripe()
    draw_white_stripe()
    draw_black_stripe()
    draw_white_stripe()
    draw_black_stripe()
    draw_white_stripe()
    draw_black_stripe()
    draw_white_stripe()
    draw_black_stripe()
    draw_white_stripe()

def draw_squares(w:turtle.Screen, t:turtle.Turtle):
    print("Drawing squares...")
    def draw_square_one():
        t.color("black")
        for f in range(70):
            t.forward(200) #
            t.right(90)
            t.forward(1)
            t.right(90)
            t.forward(200)
            t.left(90)
            t.forward(1)
            t.left(90)


    def draw_square_two():
        t.color("purple")
        for f in range(40):
            t.forward(140)
            t.right(90)
            t.forward(1)
            t.right(90)
            t.forward(140)
            t.left(90)
            t.forward(1)
            t.left(90)

    def draw_square_three():
        t.color("white")
        for f in range(20):
            t.forward(70)
            t.right(90)
            t.forward(1)
            t.right(90)
            t.forward(70)
            t.left(90)
            t.forward(1)
            t.left(90)

    draw_square_one()
    t.up()
    t.left(90)
    t.forward(110)
    t.right(90)
    t.forward(30)
    t.down()
    draw_square_two()
    t.up()
    t.left(90)
    t.forward(60)
    t.right(90)
    t.forward(35)
    t.down()
    draw_square_three()


w = turtle.Screen() # Creates a playground for turtles
w.bgcolor("aqua")
t = turtle.Turtle() # Create a turtle, assign to alex
t.speed(0)



#draw_zebra_stripes(w,t)
#draw_jail_bird(w,t)
draw_squares(w,t)

w.mainloop() # Wait for user to close window