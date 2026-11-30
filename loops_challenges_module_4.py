def q(n):
    print(f"\n--- Q{n} ---")


# 1. Print all 4-digit numbers where the product of the first two digits
# equals the product of the last two digits.
# Valid Example: 1441 -> (1 x 4) == (4 x 1) -> 4 == 4 (valid)
# Invalid Example: 2356 -> (2 x 3) == (5 x 6) -> 6 == 30 (not valid)
q(1)
for num in range(1000, 10000):
    d1 = num // 1000
    d2 = (num // 100) % 10
    d3 = (num // 10) % 10
    d4 = num % 10
    if d1 * d2 == d3 * d4:
        print(num, end=" ")
print()

# 2. For n between 100 and 999, print all numbers where the sum of their digits
# raised to their own position is equal to the number.
# Valid Example: 135: 1^1 + 3^2 + 5^3 = 1 + 9 + 125 = 135 (valid)
# Invalid Example: 123: 1^1 + 2^2 + 3^3 = 1 + 4 + 27 = 32 (not valid)
q(2)
for num in range(100, 1000):
    d1 = num // 100
    d2 = (num // 10) % 10
    d3 = num % 10
    if d1 ** 1 + d2 ** 2 + d3 ** 3 == num:
        print(num)

# 3. Find all numbers less than 1000 which equal the sum of the factorials of their digits.
# Valid Example: 145: 1! + 4! + 5! = 1 + 24 + 120 = 145 (valid)
# Invalid Example: 123: 1! + 2! + 3! = 1 + 2 + 6 = 9 (not valid)
q(3)
for num in range(1, 1000):
    temp = num
    total = 0
    while temp > 0:
        digit = temp % 10
        fact = 1
        for i in range(2, digit + 1):
            fact *= i
        total += fact
        temp //= 10
    if total == num:
        print(num)