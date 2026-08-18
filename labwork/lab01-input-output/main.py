# DEV 108 Lab Activity 1
# [07/09/2026]
# [Jack Miller]

# Start writing your code below.
# Click the "Run" button (or run this file in the terminal with: python main.py)
# to see your output in the terminal window.
# Good luck! You can do this - please don't use any AI tools to do this assignment. 
# That violates the AI Policy for this class and puts your learning at a disadvantage. 
print("Hello, World!")
var1 = 10
var2 = 55
var3 = var1 + var2
print(var1, " + ", var2, " = ", var3)
print(var1, " * ", var2, " * ", var3, " = ", var1*var2*var3)
firstName = "Jack"
lastName = "Miller"
major = "Cybersecurity"
print("My name is ", firstName, " ", lastName, ".")
print("My major is ", major, ".")
num1= int(input("Pick a number from 1 - 100: "))
print("You entered: ", num1, ".")
num2= int(input("Pick a number from 10 - 10000: "))
print("You entered: ", num2, ".")
print(num1, " * ", num2, " = ", num1*num2, ".")
loopCount = int(input("Pick a number from 1 - 20: "))
luckyNumber = int(input("Pick a number from 1 - 20 that speaks to you: "))
giantNum = luckyNumber
for i in range(loopCount):
    giantNum = giantNum * luckyNumber
print("If you took your favorite pick, ", luckyNumber, " and put it to the power of ", loopCount, "it would be equal to: ", giantNum)
if giantNum > 1000:
    print("You might consider that pretty big!")
