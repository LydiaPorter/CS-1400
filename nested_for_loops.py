def star_pattern_1(size):
    star = "*"
    for i in range(size):
        print(star)
        star += "*" # add a star

def star_pattern_2(size, stars):
    for i in range(size):
        print(stars[:size-i])

def star_pattern_3(size, stars):
    for i in range(size):
        print(spaces[:i], stars[:size-i])

def star_pattern_4(size, stars, spaces):
    for i in range(size):
        print(spaces[:size-i], stars[size-i:])
        
def star_pattern_5(spaces):
    stars = "*"
    fewer_spaces = "         "
    right_counter = 19 # count index for the RIGHT SIDE of the bottom half
    left_counter = 0
    many_stars = "********************"
    for i in range(20):
        if i == 0:
             print(fewer_spaces[i:(i+10)], stars[:]) # this should not be happening to iterations > 10
        elif i > 0 and i < 10: # start top half of "diamond"
            stars = stars + "**" # don't add two stars to the first line
            print(fewer_spaces[i:(i+10)], stars[:]) # this should not be happening to iterations > 10
        elif i > 10: # start bottom half of "diamond"
            right_counter -= 2 #size -2 cause we're deleting one star on each side? 
            left_counter += 1
            print(spaces[:left_counter], many_stars[:right_counter]) 

size = 20
spaces = "                    " # 20 spaces
stars = "********************"

# call the methods
#print("Drawing star pattern #1")
#star_pattern_1(size)
#print("Drawing star pattern #2")
#star_pattern_2(size, stars)
#print("Drawing star pattern #3")
#star_pattern_3(size, stars)     
#print("Drawing star pattern #4")
#star_pattern_4(size, stars, spaces)  
print("Drawing star pattern 5")
star_pattern_5(spaces)