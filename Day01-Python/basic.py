# ============================================================
# DAY 1 - PYTHON FUNDAMENTALS
# 20-Day Placement Preparation
# ============================================================


# ============================================================
# 1. VARIABLES
# ============================================================

name = "Abhi"
age = 22
percentage = 90.0
is_student = True

print("Name:", name)
print("Age:", age)
print("Percentage:", percentage)
print("Student:", is_student)


# ============================================================
# 2. DATA TYPES
# ============================================================

name = "Abhi"                    # String
age = 22                         # Integer
percentage = 90.0                # Float
is_selected = False              # Boolean

skills = ["Python", "SQL"]       # List
numbers = (10, 20, 30)           # Tuple
unique_numbers = {10, 20, 30}   # Set

student = {
    "name": "Abhi",
    "age": 22
}                                # Dictionary

print(type(name))
print(type(age))
print(type(percentage))
print(type(is_selected))
print(type(skills))
print(type(numbers))
print(type(unique_numbers))
print(type(student))


# ============================================================
# 3. INPUT AND OUTPUT
# ============================================================

# input() always returns a string

user_name = input("Enter your name: ")
print("Hello", user_name)

# Converting input into integer
# age = int(input("Enter your age: "))
# print("Your age is:", age)


# ============================================================
# 4. ARITHMETIC OPERATORS
# ============================================================

a = 10
b = 3

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor Division:", a // b)
print("Modulus:", a % b)
print("Power:", a ** b)


# ============================================================
# 5. COMPARISON OPERATORS
# ============================================================

a = 10
b = 20

print(a == b)    # Equal to
print(a != b)    # Not equal to
print(a > b)     # Greater than
print(a < b)     # Less than
print(a >= b)    # Greater than or equal to
print(a <= b)    # Less than or equal to


# ============================================================
# 6. LOGICAL OPERATORS
# ============================================================

age = 22
id = True

print(age >= 18 and id)
print(age >= 18 or id)
print(not id)


# ============================================================
# 7. IF, ELIF, ELSE
# ============================================================

marks = 85

if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 60:
    print("Grade C")
else:
    print("Fail")


# ============================================================
# 8. FOR LOOP
# ============================================================

for i in range(1, 6):
    print(i)


# ============================================================
# 9. WHILE LOOP
# ============================================================

i = 1

while i <= 5:
    print(i)
    i += 1


# ============================================================
# 10. LIST
# ============================================================

skills = ["Python", "SQL", "HTML", "CSS"]

print(skills)
print(skills[0])
print(skills[1])

# Lists are mutable
skills[0] = "Java"
print(skills)


# ============================================================
# 11. TUPLE
# ============================================================

numbers = (10, 20, 30, 40)

print(numbers)
print(numbers[0])

# Tuples are immutable
# numbers[0] = 100     # This will cause an error


# ============================================================
# 12. SET
# ============================================================

numbers = {10, 20, 30, 20, 10}

print(numbers)

# Duplicate values are automatically removed


# ============================================================
# 13. DICTIONARY
# ============================================================

student = {
    "name": "Abhi",
    "age": 22,
    "course": "MCA"
}

print(student)
print(student["name"])
print(student["course"])


# ============================================================
# 14. FUNCTIONS
# ============================================================

def add(a, b):
    return a + b


result = add(10, 20)
print("Result:", result)


def greet(name):
    print("Hello", name)


greet("Abhi")


# ============================================================
# 15. BREAK
# ============================================================

for i in range(1, 10):

    if i == 5:
        break

    print(i)


# ============================================================
# 16. CONTINUE
# ============================================================

for i in range(1, 6):

    if i == 3:
        continue

    print(i)


# ============================================================
# 17. BASIC TYPE CONVERSION
# ============================================================

number = "100"

integer_number = int(number)
float_number = float(number)

print(integer_number)
print(float_number)

number = 100
text = str(number)

print(text)
print(type(text))


# ============================================================
# 18. IMPORTANT INTERVIEW POINTS
# ============================================================

"""
1. Python is a high-level, interpreted, dynamically typed,
   general-purpose programming language.

2. Python variables do not require explicit type declaration.

3. input() returns a string.

4. List is mutable.

5. Tuple is immutable.

6. Set stores unique values.

7. Dictionary stores data in key-value pairs.

8. for loop is generally used when we know the sequence
   or range we want to iterate over.

9. while loop continues as long as its condition is True.

10. break terminates the loop.

11. continue skips the current iteration.

12. A function is a reusable block of code.

13. = is assignment.

14. == is comparison.

15. % gives the remainder.

16. // performs floor division.
"""