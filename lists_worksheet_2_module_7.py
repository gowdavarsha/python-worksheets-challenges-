def q(n):
    print(f"\n--- Q{n} ---")


# 1. Task: Write a Python program to sum all the items in a list.
# Sample input: [1, 2, 3, 4, 5]
# Output: 15
q(1)
nums = [1, 2, 3, 4, 5]
total = 0
for n in nums:
    total += n
print(total)


# 2. Task: Write a Python program to multiply all the items in a list.
# Sample input: [1, 2, 3, 4]
# Output: 24
q(2)
nums = [1, 2, 3, 4]
product = 1
for n in nums:
    product *= n
print(product)


# 3. Task: Write a Python program to get the largest number from a list.
# Sample input: [1, 2, 3, 4, 5]
# Output: 5
q(3)
nums = [1, 2, 3, 4, 5]
print(max(nums))


# 4. Task: Write a Python program to get the smallest number from a list.
# Sample input: [1, 2, 3, 4, 5]
# Output: 1
q(4)
nums = [1, 2, 3, 4, 5]
print(min(nums))


# 5. Task: Write a Python program to count the number of strings where the string length is 2 or more
# and the first and last character are the same from a given list of strings.
# Sample input: ['abc', 'xyz', 'aba', '1221']
# Output: 2
q(5)
words = ['abc', 'xyz', 'aba', '1221']
count = 0
for w in words:
    if len(w) >= 2 and w[0] == w[-1]:
        count += 1
print(count)


# 6. Task: Write a Python program to get a list, sorted in increasing order by the last element
# in each tuple from a given list of non-empty tuples.
# Sample input: [(2, 5), (1, 2), (4, 4), (2, 3), (2, 1)]
# Output: [(2, 1), (1, 2), (2, 3), (4, 4), (2, 5)]
q(6)
tuples = [(2, 5), (1, 2), (4, 4), (2, 3), (2, 1)]
print(sorted(tuples, key=lambda t: t[-1]))


# 7. Task: Write a Python program to remove duplicates from a list.
# Sample input: [1, 2, 3, 2, 4, 3, 5]
# Output: [1, 2, 3, 4, 5]
q(7)
nums = [1, 2, 3, 2, 4, 3, 5]
print(sorted(set(nums)))


# 8. Task: Write a Python program to check if a list is empty or not.
# Sample input: []
# Output: List is empty
q(8)
items = []
if not items:
    print("List is empty")
else:
    print("List is not empty")


# 9. Task: Write a Python program to clone or copy a list.
# Sample input: [1, 2, 3, 4]
# Output: [1, 2, 3, 4]
q(9)
original = [1, 2, 3, 4]
clone = original.copy()
print(clone)


# 10. Task: Write a Python program to find the list of words that are longer than n from a given list of words.
# Sample input: ['hello', 'world', 'python', 'is', 'great'], n = 4
# Output: ['hello', 'world', 'python', 'great']
q(10)
words = ['hello', 'world', 'python', 'is', 'great']
n = 4
print([w for w in words if len(w) > n])


# 11. Task: Write a Python program to find the common elements between two lists.
# Sample input: [1, 2, 3, 4], [3, 4, 5, 6]
# Output: [3, 4]
q(11)
a = [1, 2, 3, 4]
b = [3, 4, 5, 6]
print([x for x in a if x in b])


# 12. Task: Write a Python program to flatten a shallow list.
# Sample input: [[1, 2], [3, 4], [5, 6]]
# Output: [1, 2, 3, 4, 5, 6]
q(12)
nested = [[1, 2], [3, 4], [5, 6]]
print([item for sub in nested for item in sub])


# 13. Task: Write a Python program to create a list of squares from 1 to 10 using list comprehension.
# Sample input: Range: 1 to 10
# Output: [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
q(13)
print([n ** 2 for n in range(1, 11)])


# 14. Task: Write a Python program to create a list of even numbers from a given list
# using list comprehension.
# Sample input: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# Output: [2, 4, 6, 8, 10]
q(14)
nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print([n for n in nums if n % 2 == 0])


# 15. Task: Write a Python program to remove all occurrences of a specific element from a list.
# Sample input: [1, 2, 3, 2, 4, 2, 5], element to remove: 2
# Output: [1, 3, 4, 5]
q(15)
nums = [1, 2, 3, 2, 4, 2, 5]
remove = 2
print([n for n in nums if n != remove])


# 16. Task: Write a Python program to insert an element at a specified position in a list.
# Sample input: [1, 2, 3, 4], element: 5, position: 2
# Output: [1, 2, 5, 3, 4]
q(16)
nums = [1, 2, 3, 4]
nums.insert(2, 5)
print(nums)


# 17. Task: Write a Python program to combine two lists into a dictionary.
# Sample input: ['a', 'b', 'c'], [1, 2, 3]
# Output: {'a': 1, 'b': 2, 'c': 3}
q(17)
keys = ['a', 'b', 'c']
values = [1, 2, 3]
print(dict(zip(keys, values)))


# 18. Task: Write a Python program to unzip a list of tuples into individual lists.
# Sample input: [(1, 'a'), (2, 'b'), (3, 'c')]
# Output: [1, 2, 3], ['a', 'b', 'c']
q(18)
pairs = [(1, 'a'), (2, 'b'), (3, 'c')]
numbers, letters = zip(*pairs)
print(list(numbers), list(letters), sep=", ")


# 19. Task: Write a Python program to create a list of numbers from 1 to 20, where each number
# is squared if it is even, and cubed if it is odd.
# Sample input: Range: 1 to 20
# Output: [1, 4, 27, 16, 125, 36, 343, 64, 729, 100, 1331, 144, 2197, 196, 3375, 256, 4913, 324, 6859, 400]
q(19)
print([n ** 2 if n % 2 == 0 else n ** 3 for n in range(1, 21)])


# 20. Task: Write a Python program to create a 3x3 matrix using nested list comprehensions.
# Sample input: Rows: 3, Columns: 3
# Output: [[0, 0, 0], [1, 1, 1], [2, 2, 2]]
q(20)
rows, cols = 3, 3
print([[i for j in range(cols)] for i in range(rows)])


# 21. Task: Write a Python function to reverse a list at a specific location.
# Sample input: [1, 2, 3, 4, 5, 6], position: 3
# Output: [1, 2, 3, 6, 5, 4]
q(21)
def reverse_at(lst, position):
    return lst[:position] + lst[position:][::-1]

print(reverse_at([1, 2, 3, 4, 5, 6], 3))


# 22. Task: Write a Python function to find the length of the longest increasing sub-sequence
# in a list of numbers.
# Sample input: [10, 22, 9, 33, 21, 50, 41, 60, 80]
# Output: 6
# (The longest increasing subsequence is [10, 22, 33, 50, 60, 80])
q(22)
def lis_length(nums):
    if not nums:
        return 0
    dp = [1] * len(nums)
    for i in range(len(nums)):
        for j in range(i):
            if nums[j] < nums[i]:
                dp[i] = max(dp[i], dp[j] + 1)
    return max(dp)

print(lis_length([10, 22, 9, 33, 21, 50, 41, 60, 80]))


# 23. Task: Write a Python function that generates all the permutations of the elements in a given list.
# Sample input: [1, 2, 3]
# Output: [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]
q(23)
def permutations(lst):
    if len(lst) <= 1:
        return [lst[:]]
    result = []
    for i in range(len(lst)):
        for p in permutations(lst[:i] + lst[i + 1:]):
            result.append([lst[i]] + p)
    return result

print(permutations([1, 2, 3]))


# 24. Task: Write a Python function to find the k-th smallest element in a list.
# Sample input: [7, 10, 4, 3, 20, 15], k = 3
# Output: 7
q(24)
def kth_smallest(lst, k):
    return sorted(lst)[k - 1]

print(kth_smallest([7, 10, 4, 3, 20, 15], 3))


# 25. Task: Write a Python function to check if a given list is a palindrome
# (reads the same forwards and backwards).
# Sample input: [1, 2, 3, 2, 1]
# Output: True
q(25)
def is_palindrome(lst):
    return lst == lst[::-1]

print(is_palindrome([1, 2, 3, 2, 1]))


# 26. Task: Write a Python function to find the union and intersection of two lists.
# Sample input: [1, 2, 3, 4], [3, 4, 5, 6]
# Output: Union: [1, 2, 3, 4, 5, 6]
# Intersection: [3, 4]
q(26)
def union_intersection(a, b):
    union = sorted(set(a) | set(b))
    intersection = sorted(set(a) & set(b))
    return union, intersection

u, i = union_intersection([1, 2, 3, 4], [3, 4, 5, 6])
print("Union:", u)
print("Intersection:", i)


# 27. Task: Write a Python function to remove duplicates from a list while preserving
# the original order of the remaining elements.
# Sample input: [1, 2, 2, 3, 4, 4, 5, 6, 5]
# Output: [1, 2, 3, 4, 5, 6]
q(27)
def remove_duplicates(lst):
    result = []
    for x in lst:
        if x not in result:
            result.append(x)
    return result

print(remove_duplicates([1, 2, 2, 3, 4, 4, 5, 6, 5]))


# 28. Task: Write a Python function to find the maximum sum sub-sequence in a list
# (sub-sequence, not necessarily contiguous).
# Sample input: [2, -1, 2, 3, 4, -5]
# Output: 11
# (The maximum sum subsequence is 2 + 2 + 3 + 4)
q(28)
def max_sum_subsequence(nums):
    positives = [n for n in nums if n > 0]
    if positives:
        return sum(positives)
    return max(nums)

print(max_sum_subsequence([2, -1, 2, 3, 4, -5]))


# 29. Task: Write a Python function to find the longest common subsequence between two lists.
# Sample input: [1, 3, 4, 1, 2, 3, 4, 1], [3, 4, 1, 2, 1, 3]
# Output: [3, 4, 1, 3]
q(29)
def lcs(a, b):
    n, m = len(a), len(b)
    dp = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if a[i - 1] == b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    result = []
    i, j = n, m
    while i > 0 and j > 0:
        if a[i - 1] == b[j - 1]:
            result.append(a[i - 1])
            i -= 1
            j -= 1
        elif dp[i - 1][j] >= dp[i][j - 1]:
            i -= 1
        else:
            j -= 1
    return result[::-1]

print(lcs([1, 3, 4, 1, 2, 3, 4, 1], [3, 4, 1, 2, 1, 3]))