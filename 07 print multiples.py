def print_multiples(n):
    for i in range(1, 7):
        print(n * i, end="\t")
    print()

def print_multiplication_table():
    for i in range(1,7):
        #print_multiples(i)
        n=i
        for i in range(1, 7):
            print(n * i, end="\t")
        print()

print_multiplication_table()
