# ============================================================
# DAY 2 - PYTHON OOP FUNDAMENTALS
# 20-Day Placement Preparation
# ============================================================


# ============================================================
# 1. CLASS AND OBJECT
# ============================================================

class Student:
    pass


student1 = Student()
student2 = Student()

print("Student objects created")
print(student1)
print(student2)


# ============================================================
# 2. CONSTRUCTOR - __init__()
# ============================================================

class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age


student1 = Student("Abhi", 22)

print("Name:", student1.name)
print("Age:", student1.age)


# ============================================================
# 3. self KEYWORD
# ============================================================

class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)


student1 = Student("Sathvika", 23)

student1.display()


# ============================================================
# 4. INSTANCE VARIABLES
# ============================================================

class Employee:

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary


employee1 = Employee("Abhi", 50000)
employee2 = Employee("Rahul", 60000)

print("Employee 1:", employee1.name, employee1.salary)
print("Employee 2:", employee2.name, employee2.salary)


# ============================================================
# 5. INSTANCE METHODS
# ============================================================

class Calculator:

    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b


calculator = Calculator()

print("Addition:", calculator.add(10, 20))
print("Subtraction:", calculator.subtract(20, 10))


# ============================================================
# 6. ENCAPSULATION
# ============================================================

class BankAccount:

    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        self.__balance += amount

    def get_balance(self):
        return self.__balance


account = BankAccount(1000)

account.deposit(500)

print("Bank balance:", account.get_balance())


# ============================================================
# 7. INHERITANCE
# ============================================================

class Animal:

    def eat(self):
        print("Animal is eating")


class Dog(Animal):

    def bark(self):
        print("Dog is barking")


dog = Dog()

dog.eat()
dog.bark()


# ============================================================
# 8. MULTILEVEL INHERITANCE
# ============================================================

class Grandparent:

    def property(self):
        print("Grandparent property")


class Parent(Grandparent):

    def house(self):
        print("Parent house")


class Child(Parent):

    def education(self):
        print("Child education")


child = Child()

child.property()
child.house()
child.education()


# ============================================================
# 9. POLYMORPHISM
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
# 10. METHOD OVERRIDING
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
# 11. ABSTRACTION
# ============================================================

from abc import ABC, abstractmethod


class Vehicle(ABC):

    @abstractmethod
    def start(self):
        pass


class Car(Vehicle):

    def start(self):
        print("Car started")


car = Car()

car.start()


# ============================================================
# 12. PRACTICAL OOP EXAMPLE
# ============================================================

class Employee:

    def __init__(self, name, employee_id, salary):
        self.name = name
        self.employee_id = employee_id
        self.salary = salary

    def display(self):
        print("Employee Name:", self.name)
        print("Employee ID:", self.employee_id)
        print("Salary:", self.salary)


employee = Employee("Abhi", 101, 50000)

employee.display()


# ============================================================
# INTERVIEW NOTES
# ============================================================

"""
OOP = Object-Oriented Programming

1. Class
   A class is a blueprint for creating objects.

2. Object
   An object is an instance of a class.

3. __init__()
   It is used to initialize object attributes.

4. self
   self refers to the current object.

5. Instance Variable
   A variable associated with a particular object.

6. Instance Method
   A method that works with an object and uses self.

7. Encapsulation
   Bundling data and methods together and controlling
   access to internal data.

8. Inheritance
   A child class can reuse and extend the functionality
   of a parent class.

9. Polymorphism
   The same method/interface can have different behavior
   for different objects.

10. Abstraction
    Hiding implementation details and exposing only
    necessary functionality.

Four pillars of OOP:

1. Encapsulation
2. Inheritance
3. Polymorphism
4. Abstraction
"""