
import datetime

name = input("Enter your name: ")

hour = datetime.datetime.now().hour

print("Hello", name, "!")

if hour < 12:
    print("Good Morning!")
elif hour < 17:
    print("Good Afternoon!")
else:
    print("Good Evening!")

print("Welcome to Python Programming!")
print("Have a nice day!")
