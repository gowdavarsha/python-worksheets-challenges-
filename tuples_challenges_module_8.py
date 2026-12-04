def q(n):
    print(f"\n--- Q{n} ---")


# 1. Description: Write a function that accepts a tuple and returns a new tuple with only unique elements,
# preserving the original order.
# This task is useful for removing duplicates from a tuple while ensuring the order of elements remains unchanged.
# Input: t = (1, 2, 2, 3, 1, 4)
# Output: (1, 2, 3, 4)
q(1)
def unique_tuple(t):
    result = []
    for x in t:
        if x not in result:
            result.append(x)
    return tuple(result)

print(unique_tuple((1, 2, 2, 3, 1, 4)))


# 2. Description: Remove duplicate tuples from a list of tuples and print the unique tuples only.
# This is important for ensuring data integrity and is frequently used in database and data analysis tasks.
# Input: lst = [(1, 2), (3, 4), (1, 2), (5, 6)]
# Output: [(1, 2), (3, 4), (5, 6)]
q(2)
lst = [(1, 2), (3, 4), (1, 2), (5, 6)]
unique = []
for t in lst:
    if t not in unique:
        unique.append(t)
print(unique)


# 3. Description: Order a list of tuples using an external list that defines the custom order for sorting.
# This skill is valuable for implementing custom sorting logic when default Python sorting isn't sufficient.
# Input: lst = [('b', 2), ('a', 1), ('c', 3)], order = ['a', 'b', 'c']
# Output: [('a', 1), ('b', 2), ('c', 3)]
q(3)
lst = [('b', 2), ('a', 1), ('c', 3)]
order = ['a', 'b', 'c']
print(sorted(lst, key=lambda t: order.index(t[0])))


# 4. Description: Given a tuple matrix (tuple of tuples), add elements row-wise and print the result as a list.
# This demonstrates processing multi-dimensional tuple data, a common need in scientific and tabular data analysis.
# Input: t = ((1, 2, 3), (4, 5, 6), (7, 8, 9))
# Output: [6, 15, 24]
q(4)
t = ((1, 2, 3), (4, 5, 6), (7, 8, 9))
print([sum(row) for row in t])


# 5. Description: Calculate the average of each column in a tuple of tuples and display the result as a list.
# This is helpful for column-wise statistics and is frequently seen in spreadsheet-like computations.
# Input: t = ((10, 10, 10, 12), (30, 45, 56, 45), (81, 80, 39, 32), (1, 2, 3, 4))
# Output: [30.5, 34.25, 27.0, 23.25]
q(5)
t = ((10, 10, 10, 12), (30, 45, 56, 45), (81, 80, 39, 32), (1, 2, 3, 4))
print([sum(col) / len(col) for col in zip(*t)])


# 6. Description: Flatten a tuple that contains lists as elements into a single tuple containing all the items.
# This helps in unifying data structures for easier processing and analysis.
# Input: t = ([1, 2], [3, 4], [5, 6])
# Output: (1, 2, 3, 4, 5, 6)
q(6)
t = ([1, 2], [3, 4], [5, 6])
print(tuple(x for sub in t for x in sub))


# 7. Description: Convert a nested tuple (tuple of tuples) into a dictionary with custom keys for each inner tuple.
# Such conversion is useful for representing structured data with key-value mappings for clarity and access.
# Input: t = (('x', 1), ('y', 2), ('z', 3))
# Output: {'x': 1, 'y': 2, 'z': 3}
q(7)
t = (('x', 1), ('y', 2), ('z', 3))
print(dict(t))


# 8. Description: Given a string, convert it to a tuple of its characters, treating each character as an element.
# This exercise is handy for data parsing and for character-level processing of strings.
# Input: s = "python"
# Output: ('p', 'y', 't', 'h', 'o', 'n')
q(8)
s = "python"
print(tuple(s))


# 9. Description: Given a list of tuples, count and print the number of elements before encountering a tuple in the list.
# This teaches control flow and type checking within mixed-type data collections.
# Input: lst = [1, 2, 3, (4, 5), 6]
# Output: 3
q(9)
lst = [1, 2, 3, (4, 5), 6]
count = 0
for item in lst:
    if isinstance(item, tuple):
        break
    count += 1
print(count)


# 10. Description: Remove tuples from a list where every element is None, keeping only valid data tuples.
# This is a real-world data cleaning task commonly required when working with incomplete or missing data.
# Input: lst = [(None, None), (1, 2), (None, 3), (4, 5), (None, None)]
# Output: [(1, 2), (None, 3), (4, 5)]
q(10)
lst = [(None, None), (1, 2), (None, 3), (4, 5), (None, None)]
print([t for t in lst if not all(x is None for x in t)])