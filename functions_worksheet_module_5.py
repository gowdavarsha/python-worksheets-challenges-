import math


def q(n):
    print(f"\n--- Q{n} ---")


# 1. Write a function print_details(name, age) that prints a sentence using both parameters.
# Sample data: print_details("Alice", 25)
# Expected output: Name: Alice, Age: 25
q(1)
def print_details(name, age):
    print(f"Name: {name}, Age: {age}")

print_details("Alice", 25)


# 2. Write a function multiply(x, y) that returns the product of its two arguments.
# Sample data: result = multiply(4, 5); print(result)
# Expected output: 20
q(2)
def multiply(x, y):
    return x * y

result = multiply(4, 5)
print(result)


# 3. Write a function greet_person(name, greeting) that prints a personalized message like "Hello, John!"
# using the arguments.
# Sample data: greet_person("John", "Hi")
# Expected output: Hi, John!
q(3)
def greet_person(name, greeting):
    print(f"{greeting}, {name}!")

greet_person("John", "Hi")


# 4. Write a function area_of_circle(radius) that returns the area (pi r^2) of a circle for the given radius.
# Sample data: print(area_of_circle(3))
# Expected output: 28.274333882308138
q(4)
def area_of_circle(radius):
    return math.pi * radius ** 2

print(area_of_circle(3))


# 5. Write a function is_negative(number) that returns True if the number is negative, else False.
# Sample data: print(is_negative(-7)); print(is_negative(0))
# Expected output: True, False
q(5)
def is_negative(number):
    return number < 0

print(is_negative(-7))
print(is_negative(0))


# 6. Write a function grade(score) that returns 'A' if score >= 90, 'B' if 80 <= score < 90,
# 'C' if 70 <= score < 80, and 'F' for anything less.
# Sample data: print(grade(85)); print(grade(72)); print(grade(50))
# Expected output: B, C, F
q(6)
def grade(score):
    if score >= 90:
        return 'A'
    elif score >= 80:
        return 'B'
    elif score >= 70:
        return 'C'
    else:
        return 'F'

print(grade(85))
print(grade(72))
print(grade(50))


# 7. Write a function sign(num) that returns 'Positive' if num > 0, 'Negative' if num < 0,
# and 'Zero' if num == 0.
# Sample data: print(sign(10)); print(sign(-4)); print(sign(0))
# Expected output: Positive, Negative, Zero
q(7)
def sign(num):
    if num > 0:
        return 'Positive'
    elif num < 0:
        return 'Negative'
    else:
        return 'Zero'

print(sign(10))
print(sign(-4))
print(sign(0))


# 8. Write a function power(base, exponent=2) that returns base raised to exponent (default is square).
# Sample data: print(power(3)); print(power(2, 5))
# Expected output: 9, 32
q(8)
def power(base, exponent=2):
    return base ** exponent

print(power(3))
print(power(2, 5))


# 9. Write a function introduction(name, country='India') that prints a message introducing
# the person and their country.
# Sample data: introduction("Sara"); introduction("Alex", "USA")
# Expected output:
# My name is Sara and I am from India.
# My name is Alex and I am from USA.
q(9)
def introduction(name, country='India'):
    print(f"My name is {name} and I am from {country}.")

introduction("Sara")
introduction("Alex", "USA")


# 10. Write a function calculate(a, b) that returns both the sum and difference of a and b.
# Sample data: s, d = calculate(10, 3); print("Sum:", s); print("Difference:", d)
# Expected output: Sum: 13, Difference: 7
q(10)
def calculate(a, b):
    return a + b, a - b

s, d = calculate(10, 3)
print("Sum:", s)
print("Difference:", d)


# 11. Write a function string_stats(s) that returns the number of vowels, consonants,
# and digits in the string s.
# Sample data: print(string_stats("Hello123"))
# Expected output on the sheet: (2, 5, 3)
q(11)
def string_stats(s):
    vowels = consonants = digits = 0
    for ch in s.lower():
        if ch in "aeiou":
            vowels += 1
        elif ch.isalpha():
            consonants += 1
        elif ch.isdigit():
            digits += 1
    return vowels, consonants, digits

print(string_stats("Hello123"))


# 12. Write a function factorial(n) that uses recursion to calculate the factorial of a number.
# Sample data: print(factorial(5))
# Expected output: 120
q(12)
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

print(factorial(5))


# 13. Write a recursive function sum_list(lst) to return the sum of all elements in a list.
# Sample data: print(sum_list([1, 2, 3, 4]))
# Expected output: 10
q(13)
def sum_list(lst):
    if not lst:
        return 0
    return lst[0] + sum_list(lst[1:])

print(sum_list([1, 2, 3, 4]))


# 14. Write a recursive function reverse_string(s) that returns the reversed string.
# Sample data: print(reverse_string("python"))
# Expected output: nohtyp
q(14)
def reverse_string(s):
    if len(s) <= 1:
        return s
    return reverse_string(s[1:]) + s[0]

print(reverse_string("python"))


# 15. Write a recursive function fibonacci(n) that returns the nth Fibonacci number.
# Sample data: print(fibonacci(6))
# Expected output: 8
q(15)
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

print(fibonacci(6))


# 16. Write a function min_max(numbers) that returns both the smallest and largest number in a list
# (use returning multiple values).
# Sample data: small, large = min_max([8, 3, 5, 2, 10])
# Expected output: Smallest: 2, Largest: 10
q(16)
def min_max(numbers):
    return min(numbers), max(numbers)

small, large = min_max([8, 3, 5, 2, 10])
print("Smallest:", small)
print("Largest:", large)
