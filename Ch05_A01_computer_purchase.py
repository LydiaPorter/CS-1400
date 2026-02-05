print("Welcome to Barker's Computer Store.  I can help you purchase a computer.")
model = input("Would you like to purchase a basic ($375.99) or advanced ($775.99) computer? Type 'Basic' or 'Advanced'.")
if model == "Basic":
    modelCost = 375.99
elif model == "Advanced":
    modelCost = 775.99
else: 
    print("Please enter a valid computer model.")

screen = input("Would you like the 38 cm screen ($75.99) or the 43 cm screen ($99.99)? Type 38 or 43.")
if screen == "38":
    screenCost = 75.99
elif screen == "43":
    screenCost = 99.99
else:
    print("Please enter a valid screen size. Type 38 or 43.")

antivirus = input("Would you like to add antivirus software for $65.99? Type Yes or No.")
if antivirus == "Yes":
    antivirusCost = 65.99
elif antivirus == "No":
    antivirusCost = 0
else: 
    print("Please enter a valid answer. Would you like to purchase antivirus software? Type Yes or No.")

printer = input("Would you like to purchase a printer for $125.00? Type Yes or No.")
if printer == "Yes":
    printerCost = 125
elif printer == "No":
    printerCost = 0
else: 
    print("Please enter a valid answer. Would you like to purchase a printer? Type Yes or No.")

webcam = input("Would you like to purchase a webcam for $599.99? Type Yes or No.")
if webcam == "Yes":
    webcamCost = 599.99
elif webcam == "No":
    webcamCost = 0
else:
    print("Please enter a valid answer. Would you like to purchase a webcam? Type Yes or No.")    

total = modelCost + screenCost + antivirusCost + printerCost + webcamCost
print("Your total is $",total, ". Thank you for shopping at Barker's Computer Store.")
