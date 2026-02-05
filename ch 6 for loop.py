def bar():
    for i in range(10):
        if i > 10:
            return
        else:
            print ("One more time")
    return

bar()
# answer = bar()
# print(answer)
# runs ten times
# when there's no return statement, py returns None