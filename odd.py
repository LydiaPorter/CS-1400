import sys

a = [5, 6, 7, 8]

def how_many_are_odd(a):
    total = 0
    for f in (a):
        if f % 2 != 0:
            total += 1
    print("The number of odds is", total)

how_many_are_odd(a)