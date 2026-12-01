# ============================================================
# DAY 1 - PYTHON BASIC INTERVIEW PROBLEMS
# ============================================================


# ============================================================
# Problem 1: Even or Odd
# ============================================================

number = int(input("Enter number: "))

if number % 2 == 0:
    print("Even")
else:
    print("Odd")


# ============================================================
# Problem 2: Positive, Negative or Zero
# ============================================================

number = int(input("Enter number: "))

if number > 0:
    print("Positive")
elif number < 0:
    print("Negative")
else:
    print("Zero")


# ============================================================
# Problem 3: Largest of Three Numbers
# ============================================================

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a >= b and a >= c:
    largest = a
elif b >= a and b >= c:
    largest = b
else:
    largest = c

print(largest, "is largest")


# ============================================================
# Problem 4: Reverse a Number
# ==================================================

number = int(input("Enter number: "))

original = number
reverse = 0

while number > 0:
    digit = number % 10
    reverse = reverse * 10 + digit
    number = number // 10

print("Reversed number:", reverse)


# ============================================================
# Problem 5: Palindrome Number
# =======================================================

number = int(input("Enter number: "))

original = number
reverse = 0

while number > 0:
    digit = number % 10
    reverse = reverse * 10 + digit
    number = number // 10

if original == reverse:
    print("Palindrome")
else:
    print("Not Palindrome")


# ============================================================
# Problem 6: Count Digits
# ===================================================

number = int(input("Enter number: "))

if number == 0:
    count = 1
else:
    count = 0

    while number != 0:
        number = number // 10
        count += 1

print("Number of digits:", count)