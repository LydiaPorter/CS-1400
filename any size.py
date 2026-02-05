def print_multiples(n,m):
    for i in range(1, m+1):
        print(n * i, end="\t")
    print()

def print_multiplication_table(o):
    for i in range (1, o):
        print_multiples(i, o)

print_multiplication_table(12) # value passed in here determines number of rows