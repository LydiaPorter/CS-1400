import sys

compass_point = input("Please enter a compass point (N, E, S, or W): ")
day = input("Please enter a day of the week: ")
day_number = input("Please enter a number 0-6: ")

def turn_clockwise(compass_point):
    if compass_point == "N":
        return "E"
    elif compass_point == "E":
        return "S"
    elif compass_point == "S":
        return "W"
    elif compass_point == "W":
        return "N"
    
    
def day_name(day):
    if day == 0:
        return "Sunday"
    elif day == 1:
        return "Monday"
    elif day == 2:
        return "Tuesday"
    elif day == 3:
        return "Wednesday"
    elif day == 4:
        return "Thursday"
    elif day == 5:
        return "Friday"
    elif day == 6:
        return "Saturday"


def day_num(day):
    if day == "Sunday":
        return 0
    elif day == "Monday":
        return 1
    elif day == "Tuesday":
        return 2
    elif day == "Wednesday":
        return 3
    elif day == "Thursday":
        return 4
    elif day == "Friday":
        return 5
    elif day == "Saturday":
        return 6


def test(did_pass):
    """ Print the result of a test. """
    linenum = sys._getframe(1).f_lineno # Get the caller’s line number.
    if did_pass:
        msg = "Test at line {0} ok.".format(linenum)
    else:
        msg = ("Test at line {0} FAILED.".format(linenum))
    print(msg)

def test_suite():
    """ Run the suite of tests for code in this module (this file).
    """
    test(turn_clockwise("N") == "E")
    test(turn_clockwise("E") == "S")
    test(turn_clockwise("S") == "W")
    test(turn_clockwise("W") == "N")
    test(turn_clockwise(42) == None)
    test(turn_clockwise("rubbish") == None)

    test(day_name(0) == "Sunday")
    test(day_name(1) == "Monday")
    test(day_name(2) == "Tuesday")
    test(day_name(3) == "Wednesday")
    test(day_name(4) == "Thursday")
    test(day_name(5) == "Friday")
    test(day_name(6) == "Saturday")
    test(day_name(42) == None)

    test(day_num("Sunday") == 0)
    test(day_num("Monday") == 1)
    test(day_num("Tuesday") == 2)
    test(day_num("Wednesday") == 3)
    test(day_num("Thursday") == 4)
    test(day_num("Friday") == 5)
    test(day_num("Saturday") == 6)
    test(day_num("Halloween") == None)


test_suite()