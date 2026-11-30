def q(n):
    print(f"\n--- Q{n} ---")


# 1. Print all 3-digit numbers such that the sum of the cubes of their digits equals the number itself.
# Example: 153 -> 1³ + 5³ + 3³ = 153
q(1)
for num in range(100, 1000):
    temp = num
    total = 0
    while temp > 0:
        digit = temp % 10
        total += digit * digit * digit
        temp //= 10
    if total == num:
        print(num)


# 2. For a given number, print its multiplication table from 1 to 10, but don't use the * operator.
q(2)
number = 7
result = 0
for i in range(1, 11):
    result += number
    print(f"{number} x {i} = {result}")


# 3. Using only loops, print all prime numbers between 2 and n (n is user input).
q(3)
n = int(input("Enter n: "))
for num in range(2, n + 1):
    is_prime = True
    for i in range(2, num):
        if num % i == 0:
            is_prime = False
            break
    if is_prime:
        print(num, end=" ")
print()

# 4. For a given number of rows, print the following number pyramid pattern:
# 1
# 1 2
# 1 2 3
# ...
# 1 2 ... n
q(4)
n = int(input("Enter rows: "))
for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()


# 5. Take an integer input and print its digits in reverse order (don't use slicing or strings).
q(5)
n = int(input("Enter a number: "))
if n == 0:
    print(0)
while n > 0:
    print(n % 10, end="")
    n //= 10
print()


# 6. Check if the input number reads the same backward as forward, using only loops and arithmetic.
q(6)
n = int(input("Enter a number: "))
original = n
rev = 0
while n > 0:
    rev = rev * 10 + n % 10
    n //= 10
if rev == original:
    print("Palindrome")
else:
    print("Not a palindrome")


# 7. Ask for two numbers and compute their Greatest Common Divisor (GCD)
# using repeated subtraction or division with loops.
q(7)
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
while b != 0:
    a, b = b, a % b
print("GCD:", a)


# 8. Print a hollow square pattern of size n (n >= 3).
# Example for n = 5:
# *****
# *   *
# *   *
# *   *
# *****
q(8)
n = int(input("Enter size (>= 3): "))
for i in range(n):
    for j in range(n):
        if i == 0 or i == n - 1 or j == 0 or j == n - 1:
            print("*", end="")
        else:
            print(" ", end="")
    print()


# 9. Take an integer and, using only loops, sum its digits repeatedly until only a single digit remains.
# Example: 9875 -> 9+8+7+5=29 -> 2+9=11 -> 1+1=2
q(9)
n = int(input("Enter a number: "))
while n >= 10:
    total = 0
    while n > 0:
        total += n % 10
        n //= 10
    n = total
print("Single digit:", n)


# 10. Input a number and count how many digits it contains, using only arithmetic and loops.
q(10)
n = int(input("Enter a number: "))
count = 0
if n == 0:
    count = 1
while n > 0:
    count += 1
    n //= 10
print("Digits:", count)


# 11. Take a number as input and calculate its factorial using loops (no recursion).
q(11)
n = int(input("Enter a number: "))
fact = 1
for i in range(2, n + 1):
    fact *= i
print("Factorial:", fact)


# 12. For n rows, print a right-aligned triangle pattern:
#     *
#    **
#   ***
#  ****
# *****
q(12)
n = int(input("Enter rows: "))
for i in range(1, n + 1):
    for s in range(n - i):
        print(" ", end="")
    for st in range(i):
        print("*", end="")
    print()


# 13. Print the sum of all odd numbers from 1 up to n (inclusive), using loops only.
q(13)
n = int(input("Enter n: "))
total = 0
for i in range(1, n + 1, 2):
    total += i
print("Sum of odd numbers:", total)


# 14. Check if a given number is a perfect number (sum of divisors excluding itself), using only loops.
q(14)
n = int(input("Enter a number: "))
total = 0
for i in range(1, n):
    if n % i == 0:
        total += i
if total == n and n > 1:
    print("Perfect number")
else:
    print("Not a perfect number")


# 15. Print all numbers from n down to 1 using a single loop.
q(15)
n = int(input("Enter n: "))
for i in range(n, 0, -1):
    print(i, end=" ")
print()


# 16. Input an integer and count how many times 0 appears in it (no strings or lists).
q(16)
n = int(input("Enter a number: "))
zeros = 0
if n == 0:
    zeros = 1
while n > 0:
    if n % 10 == 0:
        zeros += 1
    n //= 10
print("Zeros:", zeros)


# 17. Using only loops and arithmetic, compute the sum of all numbers below 1000
# that are multiples of 3 or 5.
q(17)
total = 0
for i in range(1000):
    if i % 3 == 0 or i % 5 == 0:
        total += i
print(total)


# 18. Input a number and find its smallest divisor greater than 1 (using only loops).
q(18)
n = int(input("Enter a number: "))
for i in range(2, n + 1):
    if n % i == 0:
        print("Smallest divisor:", i)
        break


# 19. For n rows, print the following double triangle pattern:
# *
# **
# ***
# **
# *
q(19)
n = int(input("Enter n: "))
for i in range(1, n + 1):
    for j in range(i):
        print("*", end="")
    print()
for i in range(n - 1, 0, -1):
    for j in range(i):
        print("*", end="")
    print()


# 20. Input n and print the nth Fibonacci number using only variable updates and a loop
# (no lists, no recursion).
q(20)
n = int(input("Enter n: "))
a, b = 0, 1
for i in range(n - 1):
    a, b = b, a + b
print("Fibonacci:", b)