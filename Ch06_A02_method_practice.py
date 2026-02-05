import sys

def days_in_month(month):
    if month == "February":
        return 28
    if month == "April" or month == "June" or month == "September" or month == "November":
        return 30
    elif month == "January" or month == "March" or month == "May" or month == "July" or month == "August" or month == "October" or month == "December":
        return 31
    

def to_secs(hours, minutes, seconds):
   int(hours)
   int(minutes)
   int(seconds)
   hours = hours * 3600
   minutes = minutes * 60
   return hours + minutes + seconds


def compare(a, b):
    if a > b:
        return 1
    elif a == b:
        return 0
    elif  a < b:
        return -1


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
    test(days_in_month("January") == 31)
    test(days_in_month("February") == 28)
    test(days_in_month("March") == 31)
    test(days_in_month("April") == 30)
    test(days_in_month("May") == 31)
    test(days_in_month("June") == 30)
    test(days_in_month("July") == 31)
    test(days_in_month("August") == 31)
    test(days_in_month("September") == 30)
    test(days_in_month("October") == 31)
    test(days_in_month("November") == 30)
    test(days_in_month("December") == 31)

    test(to_secs(2, 30, 10) == 9010)
    test(to_secs(2, 0, 0) == 7200)
    test(to_secs(0, 2, 0) == 120)
    test(to_secs(0, 0, 42) == 42)
    test(to_secs(0, -10, 10) == -590)

    test(to_secs(3, 40, 59) == 13259)
    test(to_secs(1, 30, 0) == 5400)
    test(to_secs(2, 15, 15) == 8115)  
    test(to_secs(0, 59, 60) == 3600)
    test(to_secs(4, 37, 11) == 16631)

    test(compare(5, 4) == 1)
    test(compare(7, 7) == 0)
    test(compare(2, 3) == -1)
    test(compare(42, 1) == 1)

    test(compare(37, 62) == -1)
    test(compare(62, 37) == 1)
    test(compare(4, 4) == 0)
    test(compare(15, 9) == 1)
    test(compare(3, 12) == -1)

test_suite()