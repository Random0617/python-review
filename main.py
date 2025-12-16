# Basic Python Code for Beginners

# Print a message to the console
print("Hello, World!")

# Variables and Data Types
name = "Alice"  # String
age = 25        # Integer
height = 5.5    # Float
is_student = True  # Boolean

# Display variable values
print(name, age, height, is_student)

# Basic Input
user_input = input("Enter your name: ")  # Takes input as a string
print("Hello,", user_input)

# If-Else Statement
if age > 18:
    print("You are an adult.")
else:
    print("You are a minor.")

# Loops
# For loop
for i in range(5):
    print("Iteration", i)

# While loop
count = 0
while count < 3:
    print("Count is", count)
    count += 1

# Functions
def greet(name):
    return "Hello, " + name

print(greet("Bob"))

# Lists
fruits = ["Apple", "Banana", "Cherry"]
fruits.append("Orange")  # Add an element
print(fruits[0])  # Access first element

# 2D Lists
numbers = [[0, 1, 2],[2, 3, 4],[3, 4, 5]]
print(numbers[2][2])
for row in numbers:
    print(row)

# Dictionaries
data = {"name": "Alice", "age": 25, "city": "New York"}
print(data["name"])  # Access dictionary value

# Exception Handling
try:
    result = 10 / 0  # This will cause an error
except ZeroDivisionError:
    print("Cannot divide by zero!")

# Classes and Objects
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def introduce(self):
        return f"My name is {self.name} and I am {self.age} years old."

person1 = Person("Charlie", 30)
print(person1.introduce())
