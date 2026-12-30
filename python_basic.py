name = input("Enter your name: ")
age = int(input("Enter your age: "))

mark1 = int(input("Enter mark 1: "))
mark2 = int(input("Enter mark 2: "))
mark3 = int(input("Enter mark 3: "))

total = mark1 + mark2 + mark3
average = total / 3

print("\nStudent Details")
print("Name:", name)
print("Age:", age)
print("Total:", total)
print("Average:", average)

if average >= 50:
    print("Result: PASS")
else:
    print("Result: FAIL")

marks = [mark1, mark2, mark3]
print("All Marks:", marks)
print("Highest Mark:", max(marks))
print("Lowest Mark:", min(marks))

print("\nIndividual Marks:")
for mark in marks:
    print(mark)

count = 1
while count <= 3:
    print("Python Learning", count)
    count += 1

def welcome():
    print("Welcome to Python Programming!")

welcome()