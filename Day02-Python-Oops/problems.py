# ============================================================
# DAY 2 - PYTHON OOP INTERVIEW PROBLEMS
# ============================================================


# ============================================================
# Problem 1: Student Class
# ============================================================

class Student:

    def __init__(self, name, age, course):
        self.name = name
        self.age = age
        self.course = course

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Course:", self.course)


student1 = Student("Abhi", 22, "MCA")
student2 = Student("Rahul", 23, "BCA")

student1.display()
print()

student2.display()


# ============================================================
# Problem 2: Employee Class
# ============================================================

class Employee:

    def __init__(self, name, salary, department):
        self.name = name
        self.salary = salary
        self.department = department

    def display(self):
        print("Name:", self.name)
        print("Salary:", self.salary)
        print("Department:", self.department)


employee1 = Employee("Abhi", 50000, "IT")
employee2 = Employee("Priya", 60000, "HR")

employee1.display()
print()

employee2.display()


# ============================================================
# Problem 3: Bank Account
# ============================================================

class BankAccount:

    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        self.__balance += amount

    def withdraw(self, amount):

        if amount <= self.__balance:
            self.__balance -= amount
            print("Withdrawal successful")
        else:
            print("Insufficient balance")

    def display_balance(self):
        print("Current balance:", self.__balance)


account = BankAccount(10000)

account.display_balance()

account.deposit(2000)
print("After deposit:")
account.display_balance()

account.withdraw(3000)
print("After withdrawal:")
account.display_balance()


# ============================================================
# Problem 4: Inheritance
# ============================================================

class Person:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_person(self):
        print("Name:", self.name)
        print("Age:", self.age)


class Employee(Person):

    def __init__(self, name, age, employee_id, salary):
        super().__init__(name, age)
        self.employee_id = employee_id
        self.salary = salary

    def display_employee(self):
        self.display_person()
        print("Employee ID:", self.employee_id)
        print("Salary:", self.salary)


employee = Employee("Abhi", 22, 101, 50000)

employee.display_employee()


# ============================================================
# Problem 5: Polymorphism
# ============================================================

class Dog:

    def sound(self):
        print("Dog says Bark")


class Cat:

    def sound(self):
        print("Cat says Meow")


dog = Dog()
cat = Cat()

dog.sound()
cat.sound()


# ============================================================
# Problem 6: Method Overriding
# ============================================================

class Animal:

    def sound(self):
        print("Animal makes a sound")


class Dog(Animal):

    def sound(self):
        print("Dog says Bark")


animal = Animal()
dog = Dog()

animal.sound()
dog.sound()


# ============================================================
# Problem 7: Simple Calculator Class
# ============================================================

class Calculator:

    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):

        if b != 0:
            return a / b
        else:
            return "Cannot divide by zero"


calculator = Calculator()

print("Addition:", calculator.add(10, 5))
print("Subtraction:", calculator.subtract(10, 5))
print("Multiplication:", calculator.multiply(10, 5))
print("Division:", calculator.divide(10, 5))