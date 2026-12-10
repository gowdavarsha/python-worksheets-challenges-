import math
from datetime import date


def q(n):
    print(f"\n--- Q{n} ---")


# Q1: Crafting Your First Python Object: The Power of Instance Attributes
# Scenario: Imagine you're building a digital notebook. You want each note to have its own title and content.
# What you'll learn: How to define classes and create objects with unique data.
# The magic of instance attributes in organizing information.
# Task: Design a Note class with title and content as instance attributes.
# Create two different note objects and print their details.
# Example: Suppose you create notes like "Meeting Notes" and "Grocery List".
# Expected Output:
# Meeting Notes : Discuss project status with team.
# Grocery List : Eggs, Milk, Bread
q(1)


class Note:
    def __init__(self, title, content):
        self.title = title
        self.content = content


note1 = Note("Meeting Notes", "Discuss project status with team.")
note2 = Note("Grocery List", "Eggs, Milk, Bread")
print(note1.title, ":", note1.content)
print(note2.title, ":", note2.content)

# Q2: The Mysterious Empty Class: Why Bother?
# Scenario: You're designing a game and want to reserve a class for future magical creatures - but for now, it's empty.
# What you'll learn: Why and how to define an empty class. Using pass and setting up blueprints for future code.
# Task: Create an empty MagicCreature class and show that you can still make objects from it.
# Example: You make a new MagicCreature object and print its type.
# Expected Output:
# <class '__main__.MagicCreature'>
q(2)


class MagicCreature:
    pass


creature = MagicCreature()
print(type(creature))

# Q3: Family Traits: Inheritance in Action with Vehicles and Buses
# Scenario: You're modeling a transportation system. Buses are vehicles, so shouldn't they share common features?
# What you'll learn: Inheriting attributes and methods from a parent class. The principle of code reuse and extension.
# Task: Create a Vehicle class and a Bus class that inherits from it. Demonstrate shared behavior.
# Example: Suppose you make a Bus object and call its move() method.
# Expected Output:
# Vehicle is moving
q(3)


class Vehicle:
    def move(self):
        print("Vehicle is moving")


class Bus(Vehicle):
    pass


bus = Bus()
bus.move()

# Q4: Shape Shifters: Mastering Class Inheritance
# Scenario: Imagine you're building a drawing tool. You have a general Shape, but want to specialize it into
# Circle and Square.
# What you'll learn: The basics of inheritance. How subclasses can extend or override parent class functionality.
# Task: Create a Shape class with a method called draw(). Inherit and customize in Circle and Square.
# Example: If you create a Circle and ask it to draw():
# Expected Output:
# Drawing a circle
q(4)


class Shape:
    def draw(self):
        print("Drawing a shape")


class Circle(Shape):
    def draw(self):
        print("Drawing a circle")


class Square(Shape):
    def draw(self):
        print("Drawing a square")


Circle().draw()
Square().draw()

# Q5: One for All: The Magic of Class Attributes
# Scenario: All students in a school belong to the same institution. How can you ensure this is reflected in
# every student object?
# What you'll learn: Class (static) attributes: properties shared by all instances. When and why to use them.
# Task: Define a Student class where every student has the same school_name.
# Example: If you create two students and print their school_name:
# Expected Output:
# Central High School Central High School
q(5)


class Student:
    school_name = "Central High School"

    def __init__(self, name):
        self.name = name


s1 = Student("Alice")
s2 = Student("Bob")
print(s1.school_name, s2.school_name)

# Q6: Is That What I Think It Is? Type Checking Objects
# Scenario: You're building a dynamic form. You need to know if a user input is a string, number, or something else.
# What you'll learn: How to use type() and why it's useful. Avoiding type errors in your code.
# Task: Check and print the type of various objects.
# Example: You create an integer and a string and check their types.
# Expected Output:
# <class 'int'>
# <class 'str'>
q(6)
number = 10
text = "hello"
print(type(number))
print(type(text))

# Q7: Are You One of Us? Checking Class Membership
# Scenario: You want to make sure a Bus object can access special parking. But only if it's really a Vehicle.
# What you'll learn: Using isinstance() to check an object's class or parent classes. Dynamic type safety.
# Task: Check if a Bus object is an instance of Vehicle.
# Example: You check with isinstance() for a Bus object.
# Expected Output:
# True
q(7)
bus = Bus()
print(isinstance(bus, Vehicle))

# Q8: True Descendants: Subclass Checking
# Scenario: You're building a plugin system and want to know if a new class is a valid type of plugin.
# What you'll learn: The use of issubclass(). Class relationships in Python.
# Task: Check if Bus is a subclass of Vehicle.
# Example: You use issubclass() with Bus and Vehicle.
# Expected Output:
# True
q(8)
print(issubclass(Bus, Vehicle))

# Q9: Polymorphism in the Real World: Area of Shapes
# Scenario: You're making a geometry tool. Different shapes need to compute area, but each does it differently.
# What you'll learn: Polymorphism: different classes, same interface. Practical OOP design patterns.
# Task: Create a Shape base class with an area() method, then implement it differently in Circle and Square.
# Example: If you create a Square with side 4 and call area():
# Expected Output:
# 16
q(9)


class Shape:
    def area(self):
        pass


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2


class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side * self.side


print(Square(4).area())

# Q10: All About Circles: Area and Perimeter
# Scenario: Designing a map app? You'll want to know the area covered by a circular pond!
# What you'll learn: Implementing methods with calculations. Understanding encapsulation.
# Task: Build a Circle class with area() and perimeter() methods.
# Example: For a circle of radius 3:
# Expected Output:
# 28.27
# 18.85
q(10)


class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return round(math.pi * self.radius ** 2, 2)

    def perimeter(self):
        return round(2 * math.pi * self.radius, 2)


c = Circle(3)
print(c.area())
print(c.perimeter())

# Q11: Meet the Person: Calculate Age from Date of Birth
# Scenario: Create a birthday tracker! Determine someone's age from their date of birth.
# What you'll learn: Handling dates and calculating with them. Real-world use of classes.
# Task: Make a Person class and compute age.
# Example: For a person born on 2000-05-25 (today is 2025-05-25):
# Expected Output:
# Alice is 25 years old.
q(11)


class Person:
    def __init__(self, name, dob):
        self.name = name
        self.dob = dob

    def age(self, today=None):
        if today is None:
            today = date.today()
        years = today.year - self.dob.year
        if (today.month, today.day) < (self.dob.month, self.dob.day):
            years -= 1
        return years


alice = Person("Alice", date(2000, 5, 25))
print(f"{alice.name} is {alice.age(date(2025, 5, 25))} years old.")

# Q12: The Ultimate Calculator: Basic Arithmetic by OOP
# Scenario: Build your own pocket calculator with class-based design.
# What you'll learn: Encapsulating operations in methods. Using OOP for real utilities.
# Task: Create a Calculator class with methods for add, subtract, multiply, and divide.
# Example: Adding 4 and 5, then dividing 10 by 2:
# Expected Output:
# 9
# 5.0
q(12)


class Calculator:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            return "Cannot divide by zero"
        return a / b


calc = Calculator()
print(calc.add(4, 5))
print(calc.divide(10, 2))

# Q13: The Shape Family: Hierarchies for Area and Perimeter
# Scenario: Simulate a graphics editor: various shapes with their own formulas.
# What you'll learn: Creating class hierarchies. Overriding methods for specialized behavior.
# Task: Write a Shape base class, then subclasses for Circle, Triangle, and Square, each with its own
# area/perimeter.
# Example: If you create a Triangle with base 6 and height 4 and call area():
# Expected Output:
# 12.0
q(13)


class Shape:
    def area(self):
        pass

    def perimeter(self):
        pass


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

    def perimeter(self):
        return 2 * math.pi * self.radius


class Triangle(Shape):
    def __init__(self, base, height, side1, side2):
        self.base = base
        self.height = height
        self.side1 = side1
        self.side2 = side2

    def area(self):
        return 0.5 * self.base * self.height

    def perimeter(self):
        return self.base + self.side1 + self.side2


class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side ** 2

    def perimeter(self):
        return 4 * self.side


triangle = Triangle(6, 4, 5, 5)
print(triangle.area())

# Q14: Binary Find Tree: Smart Organization
# Scenario: Organize data for fast searching, like contacts or scores.
# What you'll learn: Implementing data structures as classes. Recursion in OOP.
# Task: Build a BST class with methods for insertion and search.
# Example: Insert numbers and search for 5.
# Expected Output:
# True or False (depending on search)
q(14)


class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    def insert(self, value):
        self.root = self._insert(self.root, value)

    def _insert(self, node, value):
        if node is None:
            return Node(value)
        if value < node.value:
            node.left = self._insert(node.left, value)
        elif value > node.value:
            node.right = self._insert(node.right, value)
        return node

    def search(self, value):
        return self._search(self.root, value)

    def _search(self, node, value):
        if node is None:
            return False
        if value == node.value:
            return True
        if value < node.value:
            return self._search(node.left, value)
        return self._search(node.right, value)


tree = BST()
for number in [8, 3, 10, 1, 6, 14, 5]:
    tree.insert(number)
print(tree.search(5))
print(tree.search(20))

# Q15: Stack in Python: Undo That Move!
# Scenario: Create a feature like "undo" in a drawing app.
# What you'll learn: How to build a stack (LIFO) using classes. Using lists for stack operations.
# Task: Implement a Stack class with push and pop methods.
# Example: Push 10, then 20; pop an element.
# Expected Output:
# 20
q(15)


class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if not self.items:
            return "Stack is empty"
        return self.items.pop()


stack = Stack()
stack.push(10)
stack.push(20)
print(stack.pop())

# Q16: The Linked List: Chain Reaction
# Scenario: Store and process data efficiently, like songs in a playlist.
# What you'll learn: Building a linked list from scratch. Understanding nodes and pointers.
# Task: Write a LinkedList class with insert, delete, and display.
# Example: Add 10, then 20, and display list.
# Expected Output:
# 10 -> 20
q(16)


class ListNode:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def insert(self, data):
        new_node = ListNode(data)
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def delete(self, data):
        current = self.head
        previous = None
        while current:
            if current.data == data:
                if previous:
                    previous.next = current.next
                else:
                    self.head = current.next
                return
            previous = current
            current = current.next

    def display(self):
        values = []
        current = self.head
        while current:
            values.append(str(current.data))
            current = current.next
        print(" -> ".join(values))


ll = LinkedList()
ll.insert(10)
ll.insert(20)
ll.display()
ll.delete(10)
ll.display()

# Q17: Shopping Cart: OOP for Online Stores
# Scenario: Simulate adding/removing items and computing the bill in an online store.
# What you'll learn: Real-world application of classes. Encapsulation and methods.
# Task: Design a ShoppingCart class with add, remove, and total methods.
# Example: Add "Book" (2 x 200) and "Pen" (5 x 20); show total.
# Expected Output:
# 500
q(17)


class ShoppingCart:
    def __init__(self):
        self.items = {}

    def add(self, name, price, quantity):
        self.items[name] = {"price": price, "quantity": quantity}

    def remove(self, name):
        if name in self.items:
            del self.items[name]

    def total(self):
        total = 0
        for item in self.items.values():
            total += item["price"] * item["quantity"]
        return total


cart = ShoppingCart()
cart.add("Book", 200, 2)
cart.add("Pen", 20, 5)
print(cart.total())

# Q18: Enhanced Stack: Show Me What's Inside
# Scenario: See the current state of the stack - great for debugging.
# What you'll learn: Extending existing classes. Useful methods for state visibility.
# Task: Add a display method to your Stack class to show its elements.
# Example: Push 1, then 2; display stack.
# Expected Output:
# [1, 2]
q(18)


class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if not self.items:
            return "Stack is empty"
        return self.items.pop()

    def display(self):
        print(self.items)


stack = Stack()
stack.push(1)
stack.push(2)
stack.display()

# Q19: Queue It Up: Fair Turn for All
# Scenario: Manage waiting lines - like people in a ticket queue.
# What you'll learn: Implementing a queue (FIFO) in Python. Real-world queue management.
# Task: Build a Queue class with enqueue and dequeue methods.
# Example: Enqueue 10, then 20; dequeue once.
# Expected Output:
# 10
q(19)


class Queue:
    def __init__(self):
        self.items = []

    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        if not self.items:
            return "Queue is empty"
        return self.items.pop(0)


queue = Queue()
queue.enqueue(10)
queue.enqueue(20)
print(queue.dequeue())

# Q20: The Banking System: Managing Accounts with OOP
# Scenario: Simulate a simple bank system: create accounts, deposit, withdraw, and check balances.
# What you'll learn: Using classes for real-life simulations. Method design and data encapsulation.
# Task: Create a BankAccount class with methods for deposit, withdraw, and balance check.
# Example: Start with balance 1000, deposit 500, withdraw 300, show balance.
# Expected Output:
# 1200
q(20)


class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        self.__balance += amount

    def withdraw(self, amount):
        if amount > self.__balance:
            print("Insufficient funds")
        else:
            self.__balance -= amount

    def get_balance(self):
        return self.__balance


account = BankAccount(1000)
account.deposit(500)
account.withdraw(300)
print(account.get_balance())