# Task 1: Print "Hello, World!"
print("Hello, World!")

# Task 2: Input and Print User's Name
name = input("Enter your name: ")
print("Hello,", name)

# Task 3: Find Sum of Two Numbers
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
sum = num1 + num2
print("Sum:", sum)

# Task 4: Calculate Square of a Number
num = float(input("Enter a number: "))
square = num ** 2
print("Square:", square)

# Task 5: Swap Two Numbers Without Third Variable
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
num1, num2 = num2, num1
print("Swapped numbers: num1 =", num1, "num2 =", num2)

# Task 6: Calculate Area of a Circle
import math
radius = float(input("Enter circle radius: "))
area = math.pi * (radius ** 2)
print("Circle area:", area)

# Task 7: Convert Celsius to Fahrenheit
celsius = float(input("Enter temperature in Celsius: "))
fahrenheit = (celsius * 9/5) + 32
print("Temperature in Fahrenheit:", fahrenheit)

# Task 8: Calculate Simple Interest
principal = float(input("Enter principal amount: "))
rate = float(input("Enter interest rate (in %): "))
time = float(input("Enter time period (in years): "))
interest = (principal * rate * time) / 100
print("Simple interest:", interest)

# Task 9: Calculate Perimeter of a Rectangle
length = float(input("Enter rectangle length: "))
width = float(input("Enter rectangle width: "))
perimeter = 2 * (length + width)
print("Rectangle perimeter:", perimeter)

# Task 10: Print ASCII Value of a Character

char = input("Enter a character: ")
ascii_value = ord(char)
print("ASCII value of", char, "is", ascii_value)
