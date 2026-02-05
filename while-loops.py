def something_in_the_90s():
    guess = int(input("Guess an integer between 1 and 100: "))
    while guess > 100 or guess < 90:
        guess = int(input("Guess an integer between 1 and 100: "))
        if guess >= 90 and guess < 100:
            break
    print("Correct")
    print("Your guess number is",guess)

def something_in_the_negative_50s():
    guess = int(input("Guess an integer between -100 and 0: "))
    while guess > -50 or guess < -59:
        guess = int(input("Guess an integer between -100 and 0: "))
        if guess <= -50 and guess > -60:
            break
    print("Correct")
    print("Your guess number is",guess)

def something_larger_or_smaller():
    guess = int(input("Guess an integer outside of the range of 0 and 5: "))
    while guess <= 5 and guess >= 0:
        guess = int(input("Guess an integer outside of the range of 0 and 5: "))
        if guess <= 0 and guess >= 5:
            break
    print("Correct")
    print("Your guess number is",guess)

def exactly_12345():
    guess = int(input("Guess an integer between -1,000,000 and 1,000,000: "))
    while guess > -1000000 or guess < 1000000:
        guess = int(input("Guess an integer between -1,000,000 and 1,000,000: "))
        if guess == 12345:
            break
    print("Correct")
    print("Your guess number is",guess)


def stars_going_down():
    num_stars = int(input("Enter the number of stars you would like on the largest row: "))
    star = "*"
    for i in range(num_stars):
        print(star)
        star += "*"

def diamond():
    num_stars = int(input("Enter an ODD number of stars you would like on the largest row: "))+2
    stars = "*"
    fewer_spaces = " "*(num_stars//2)
    right_counter = num_stars -2
    left_counter = 1
    many_stars = "*"*(num_stars-4)
    spaces = " " * num_stars 
    num_stars
    for i in range(num_stars-2):
        if i == 0:
             print(fewer_spaces[i:(i+num_stars//2)],stars[:]) 
        elif i > 0 and i < num_stars//2: 
            stars = stars + "**" 
            print(fewer_spaces[i:(i+num_stars//2)], stars[:]) 
        else:
            right_counter -= 2 
            left_counter += 1
            print(spaces[:left_counter], many_stars[:right_counter]) 

#something_in_the_90s()
#something_in_the_negative_50s()
#something_larger_or_smaller()
#exactly_12345()
#stars_going_down()
diamond()