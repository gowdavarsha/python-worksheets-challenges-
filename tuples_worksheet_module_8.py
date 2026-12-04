def q(n):
    print(f"\n--- Q{n} ---")


# 1. Description: Create a tuple containing elements of various data types, including int, float, string, and bool.
# This helps understand how tuples can store heterogeneous data and is useful for practical Python applications.
# Input: No input; directly define the tuple.
# Output: (10, 3.14, "Python", True)
q(1)
t = (10, 3.14, "Python", True)
print(t)


# 2. Description: Print the first and last elements of a tuple using positive and negative indexing.
# Learn how to access tuple elements using both forward and backward indexes, which is essential for tuple manipulation.
# Input: my_tuple = (10, 20, 30, 40, 50)
# Output: 10
# 50
q(2)
my_tuple = (10, 20, 30, 40, 50)
print(my_tuple[0])
print(my_tuple[-1])


# 3. Description: Unpack a tuple into three variables and print each variable separately.
# This exercise teaches you how tuple unpacking works and is commonly used in data assignment.
# Input: t = (1, 2, 3)
# Output: 1
# 2
# 3
q(3)
t = (1, 2, 3)
a, b, c = t
print(a)
print(b)
print(c)


# 4. Description: Check if a specified value exists in a tuple and print the result.
# Use the "in" keyword to efficiently search for elements inside a tuple.
# Input: my_tuple = ('a', 'b', 'c'), Check: 'b'
# Output: True
q(4)
my_tuple = ('a', 'b', 'c')
print('b' in my_tuple)


# 5. Description: Slice a tuple to obtain a sub-tuple containing elements from index 1 to 3.
# Slicing is important for extracting parts of a tuple without modifying the original.
# Input: t = (0, 1, 2, 3, 4, 5)
# Output: (1, 2, 3)
q(5)
t = (0, 1, 2, 3, 4, 5)
print(t[1:4])


# 6. Description: Print the number of elements in a tuple using the len() function.
# Knowing the length of tuples is crucial when iterating or validating data.
# Input: t = (10, 20, 30, 40)
# Output: 4
q(6)
t = (10, 20, 30, 40)
print(len(t))


# 7. Description: Iterate through all elements in a tuple and print each one on a separate line.
# Looping over tuples is a fundamental skill for data processing and display.
# Input: t = ("apple", "banana", "cherry")
# Output: apple
# banana
# cherry
q(7)
t = ("apple", "banana", "cherry")
for item in t:
    print(item)


# 8. Description: Join two tuples together using the + operator and print the result.
# Concatenation helps combine multiple tuples into a single sequence for further processing.
# Input: t1 = (1, 2), t2 = (3, 4)
# Output: (1, 2, 3, 4)
q(8)
t1 = (1, 2)
t2 = (3, 4)
print(t1 + t2)


# 9. Description: Repeat a tuple's elements multiple times using the * operator.
# Tuple repetition is useful for generating predictable patterns or test data.
# Input: t = (5, 6)
# Output: (5, 6, 5, 6, 5, 6)
q(9)
t = (5, 6)
print(t * 3)


# 10. Description: Find and print the maximum and minimum values in a tuple of numbers.
# This is helpful for statistical analysis and summarizing numeric data in tuples.
# Input: t = (11, 3, 55, 21)
# Output: 55
# 3
q(10)
t = (11, 3, 55, 21)
print(max(t))
print(min(t))


# 11. Description: Convert a list to a tuple and a tuple to a list using built-in functions.
# Mastering conversion between these types is vital for interoperability in Python programs.
# Input: lst = [1, 2, 3], tup = (4, 5, 6)
# Output: Tuple: (1, 2, 3)
# List: [4, 5, 6]
q(11)
lst = [1, 2, 3]
tup = (4, 5, 6)
print("Tuple:", tuple(lst))
print("List:", list(tup))


# 12. Description: Add an item to a tuple by converting it to a list and back to a tuple.
# This demonstrates tuple immutability and how to work around it for adding elements.
# Input: t = (1, 2, 3), Add: 4
# Output: (1, 2, 3, 4)
q(12)
t = (1, 2, 3)
temp = list(t)
temp.append(4)
t = tuple(temp)
print(t)


# 13. Description: Remove a specific element from a tuple by converting it to a list and back.
# Removing elements from tuples is a common interview question testing immutability handling.
# Input: t = (1, 2, 3, 4), Remove: 2
# Output: (1, 3, 4)
q(13)
t = (1, 2, 3, 4)
temp = list(t)
temp.remove(2)
t = tuple(temp)
print(t)


# 14. Description: Convert a tuple of characters to a string and then back to a tuple.
# Useful for text manipulation and transitioning between data representations.
# Input: t = ('P', 'y', 't', 'h', 'o', 'n')
# Output: String: "Python"
# Tuple: ('P', 'y', 't', 'h', 'o', 'n')
q(14)
t = ('P', 'y', 't', 'h', 'o', 'n')
s = "".join(t)
print(f'String: "{s}"')
print("Tuple:", tuple(s))


# 15. Description: Convert a tuple of string numbers to a tuple of integers using comprehension.
# This is important for data cleaning and type conversion in real-world datasets.
# Input: t = (("11", "22"), ("33", "44"))
# Output: ((11, 22), (33, 44))
q(15)
t = (("11", "22"), ("33", "44"))
print(tuple(tuple(int(x) for x in sub) for sub in t))


# 16. Description: Find the index of a specified value in a tuple using the index() method.
# Locating elements within tuples is crucial for data lookup and manipulation.
# Input: t = ("cat", "dog", "rabbit"), Find: "dog"
# Output: 1
q(16)
t = ("cat", "dog", "rabbit")
print(t.index("dog"))


# 17. Description: Count how many times a particular value occurs in a tuple.
# Element frequency counting is useful for analytics and validation tasks.
# Input: t = (1, 2, 3, 2, 2, 4), Count: 2
# Output: 3
q(17)
t = (1, 2, 3, 2, 2, 4)
print(t.count(2))


# 18. Description: Reverse the order of items in a tuple and print the result.
# This practice is helpful in problems requiring reverse traversal or reordering.
# Input: t = (10, 20, 30, 40)
# Output: (40, 30, 20, 10)
q(18)
t = (10, 20, 30, 40)
print(t[::-1])


# 19. Description: Identify and print elements that occur more than once in a tuple.
# Spotting duplicates in sequences is common in data cleaning and interviews.
# Input: t = (2, 4, 6, 2, 8, 4, 6, 2)
# Output: 2, 4, 6
q(19)
t = (2, 4, 6, 2, 8, 4, 6, 2)
duplicates = []
for x in t:
    if t.count(x) > 1 and x not in duplicates:
        duplicates.append(x)
print(*duplicates, sep=", ")


# 20. Description: Check whether all elements in a tuple are unique using set comparison.
# Ensures data integrity in scenarios where duplicate values are not allowed.
# Input: t = (1, 2, 3, 4, 5)
# Output: True
q(20)
t = (1, 2, 3, 4, 5)
print(len(t) == len(set(t)))


# 21. Description: Sort a list of (name, age) tuples by the second element (age) in ascending order.
# Sorting tuples by a specific key is frequently used for ordering structured data.
# Input: lst = [("Alice", 25), ("Bob", 20), ("Eve", 22)]
# Output: [('Bob', 20), ('Eve', 22), ('Alice', 25)]
q(21)
lst = [("Alice", 25), ("Bob", 20), ("Eve", 22)]
print(sorted(lst, key=lambda x: x[1]))


# 22. Description: Sort a list of tuples by the total number of digits across all elements in each tuple.
# This requires counting the digits and sorting accordingly, which strengthens comprehension of tuple processing.
# Input: lst = [(1, 2), (10, 11), (3, 44)]
# Output: [(1, 2), (3, 44), (10, 11)]
q(22)
lst = [(1, 2), (10, 11), (3, 44)]
print(sorted(lst, key=lambda t: sum(len(str(x)) for x in t)))


# 23. Description: Change the last value in every tuple in a list to a given value.
# This shows how to modify immutable data structures by reconstructing them.
# Input: lst = [(10, 20, 40), (40, 50, 60), (70, 80, 90)], New value: 100
# Output: [(10, 20, 100), (40, 50, 100), (70, 80, 100)]
q(23)
lst = [(10, 20, 40), (40, 50, 60), (70, 80, 90)]
new_value = 100
print([t[:-1] + (new_value,) for t in lst])


# 24. Description: Remove all empty tuples from a list of tuples and print the cleaned list.
# This is useful for sanitizing input data before processing.
# Input: lst = [(), (), ('a', 'b'), ('c',)]
# Output: [('a', 'b'), ('c',)]
q(24)
lst = [(), (), ('a', 'b'), ('c',)]
print([t for t in lst if t])


# 25. Description: Count the number of tuples where every element is divisible by a given integer K.
# This builds filtering skills and strengthens logic construction for data validation.
# Input: lst = [(3, 6), (9, 12, 15), (4, 8)], K = 3
# Output: 2
q(25)
lst = [(3, 6), (9, 12, 15), (4, 8)]
K = 3
count = 0
for t in lst:
    if all(x % K == 0 for x in t):
        count += 1
print(count)


# 26. Description: From a list of tuples, keep only those where all numbers are positive.
# Filtering based on condition is commonly used for cleaning or selecting data.
# Input: lst = [(1, 2), (-3, 4), (5, 6)]
# Output: [(1, 2), (5, 6)]
q(26)
lst = [(1, 2), (-3, 4), (5, 6)]
print([t for t in lst if all(x > 0 for x in t)])


# 27. Description: For each tuple in a list, calculate the sum of its elements and print a list of the results.
# Summing elements within tuples is essential for data aggregation and analysis.
# Input: lst = [(1, 2), (2, 3), (3, 4)]
# Output: [3, 5, 7]
q(27)
lst = [(1, 2), (2, 3), (3, 4)]
print([sum(t) for t in lst])


# 28. Description: Given a list of pairs (tuples), separate each position into its own list (unzipping).
# Unzipping is key for parallel data processing and converting between row-wise and column-wise formats.
# Input: lst = [(1, 'a'), (2, 'b'), (3, 'c')]
# Output: [1, 2, 3]
# ['a', 'b', 'c']
q(28)
lst = [(1, 'a'), (2, 'b'), (3, 'c')]
numbers, letters = zip(*lst)
print(list(numbers))
print(list(letters))


# 29. Description: Convert a tuple of nested tuples into a single flat tuple.
# Flattening data structures is often needed for uniform data processing and analysis.
# Input: t = ((1, 2), (3, 4), (5, 6))
# Output: (1, 2, 3, 4, 5, 6)
q(29)
t = ((1, 2), (3, 4), (5, 6))
print(tuple(x for sub in t for x in sub))


# 30. Description: Find all unique elements present in a tuple of tuples using set logic.
# This teaches set operations and how to process nested iterable structures.
# Input: t = ((1, 2), (2, 3), (4, 5))
# Output: {1, 2, 3, 4, 5}
q(30)
t = ((1, 2), (2, 3), (4, 5))
unique = set()
for sub in t:
    unique = unique | set(sub)
print(unique)