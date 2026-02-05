P = 10000 # set the principal amount to $10,000
n = 12 # number of times compounded per year (monthly)
r = 0.08 # 8% interest rate
t = 30 # 30 years
A = P*(1+(r/n))**(n*t)
print(A)