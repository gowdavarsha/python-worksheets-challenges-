def q(n):
    print(f"\n--- Q{n} ---")


#SECTION 1: Dictionaries
# Q1: Create a dictionary to store the roll numbers (as keys) and names (as values) for 3 students.
# Sample Output: {101: 'Ravi', 102: 'Priya', 103: 'Amit'}
q(1)
students = {101: 'Ravi', 102: 'Priya', 103: 'Amit'}
print(students)

# Q2: Suppose you write a dictionary with the same key twice. What value is stored?
# Sample Input: d = {'x': 1, 'y': 2, 'x': 5}
# Sample Output: {'x': 5, 'y': 2}
q(2)
d = {'x': 1, 'y': 2, 'x': 5}
print(d)

# Q3: How can you check if the key 'fruit' exists in a dictionary called d?
# Sample Input: d = {'fruit': 'apple', 'veg': 'carrot'}
# Sample Output: True (when checked for 'fruit')
q(3)
d = {'fruit': 'apple', 'veg': 'carrot'}
print('fruit' in d)

# Q4: Count the frequency of each letter in the string "apple", store results in a dictionary, and print it.
# Sample Input: "apple"
# Sample Output: {'a': 1, 'p': 2, 'l': 1, 'e': 1}
q(4)
word = "apple"
freq = {}
for ch in word:
    freq[ch] = freq.get(ch, 0) + 1
print(freq)


#SECTION 2: Access Dictionaries

# Q1: Given marks = {'math': 75, 'science': 80}, access and print the marks for 'science'.
q(1)
marks = {'math': 75, 'science': 80}
print(marks['science'])

# Q2: What happens if you try to access a key that doesn't exist in a dictionary?
# Try to print the value for key 'english' in marks = {'math': 75}.
# Expected Output: A KeyError.
q(2)
marks = {'math': 75}
try:
    print(marks['english'])
except KeyError as e:
    print("KeyError:", e)

# Q3: How can you safely access a value for key 'history' in a dictionary scores without causing an error?
# Sample Input: scores = {'math': 80, 'science': 90}
# Expected Output: If not present, print a custom message like 'Not found'.
q(3)
scores = {'math': 80, 'science': 90}
print(scores.get('history', 'Not found'))

# Q4: Print all subjects and marks from this dictionary: student = {'math': 90, 'english': 88, 'science': 92}.
# Sample Output:
# math 90
# english 88
# science 92
q(4)
student = {'math': 90, 'english': 88, 'science': 92}
for subject, mark in student.items():
    print(subject, mark)


#SECTION 3: Change Dictionaries

# Q1: Update the age of 'Anil' from 21 to 22 in this dictionary: ages = {'Anil': 21, 'Sunita': 20}.
q(1)
ages = {'Anil': 21, 'Sunita': 20}
ages['Anil'] = 22
print(ages)

# Q2: Change multiple values at once in the dictionary: info = {'a': 10, 'b': 20}
# so that both 'a' and 'b' become 100.
q(2)
info = {'a': 10, 'b': 20}
info.update({'a': 100, 'b': 100})
print(info)

# Q3: Increase every salary in salaries = {'A': 20000, 'B': 30000} by 10%.
# Sample Output: {'A': 22000.0, 'B': 33000.0}
q(3)
salaries = {'A': 20000, 'B': 30000}
for name in salaries:
    salaries[name] = round(salaries[name] * 1.1, 2)
print(salaries)

# Q4: Assign a value to a key that doesn't exist (e.g., add 'C': 25000 to salaries). What happens?
q(4)
salaries['C'] = 25000
print(salaries)


# SECTION 4: Add Dictionary Items

# Q1: Add 'Bangalore': 12000000 to cities = {'Delhi': 18000000, 'Mumbai': 20000000}.
q(1)
cities = {'Delhi': 18000000, 'Mumbai': 20000000}
cities['Bangalore'] = 12000000
print(cities)

# Q2: Add a key 'status' with value 'active' to user = {'name': 'Riya'} only if it doesn't exist.
q(2)
user = {'name': 'Riya'}
if 'status' not in user:
    user['status'] = 'active'
print(user)

# Q3: Given a list ['dog', 'cat', 'rabbit'], create a dictionary with words as keys
# and their lengths as values.
# Expected Output: {'dog': 3, 'cat': 3, 'rabbit': 6}
q(3)
words = ['dog', 'cat', 'rabbit']
lengths = {}
for w in words:
    lengths[w] = len(w)
print(lengths)

# Q4: Merge two dictionaries: d1 = {'x': 1} and d2 = {'y': 2}.
# Expected Output: {'x': 1, 'y': 2}
q(4)
d1 = {'x': 1}
d2 = {'y': 2}
d1.update(d2)
print(d1)


# SECTION 5: Remove Dictionary Items

# Q1: Remove key 'math' from marks = {'math': 80, 'science': 85} using del.
q(1)
marks = {'math': 80, 'science': 85}
del marks['math']
print(marks)

# Q2: Use .pop() to remove 'name' from info = {'name': 'Amit', 'city': 'Pune'}
# and print the value removed.
q(2)
info = {'name': 'Amit', 'city': 'Pune'}
removed = info.pop('name')
print(removed)

# Q3: Remove all items from the dictionary: d = {'x': 1, 'y': 2}.
q(3)
d = {'x': 1, 'y': 2}
d.clear()
print(d)

# Q4: Write a program to remove key 'z' from d = {'x': 1, 'y': 2} only if it exists.
# Expected Output: If not found, print 'Key not found'.
q(4)
d = {'x': 1, 'y': 2}
if 'z' in d:
    del d['z']
else:
    print('Key not found')


#  SECTION 6: Loop Dictionaries

# Q1: Loop and print all keys in d = {'a': 10, 'b': 20, 'c': 30}.
q(1)
d = {'a': 10, 'b': 20, 'c': 30}
for key in d:
    print(key)

# Q2: Loop and print all values in the same dictionary.
q(2)
for value in d.values():
    print(value)

# Q3: Loop and print each key and its value together.
q(3)
for key, value in d.items():
    print(key, value)

# Q4: Print only the subjects with marks above 60 from
# scores = {'math': 75, 'science': 55, 'english': 82}.
# Sample Output:
# math
# english
q(4)
scores = {'math': 75, 'science': 55, 'english': 82}
for subject, mark in scores.items():
    if mark > 60:
        print(subject)


#  SECTION 7: Copy Dictionaries 

# Q1: Make a shallow copy of d = {'p': 2, 'q': 3} and print the copy.
q(1)
d = {'p': 2, 'q': 3}
d_copy = d.copy()
print(d_copy)

# Q2: Show what happens when you do b = a with a = {'x': [1, 2]} and then modify b['x'].
# What happens to a?
q(2)
a = {'x': [1, 2]}
b = a
b['x'].append(3)
print("a:", a)
print("b:", b)

# Q3: Make a copy of original = {'car': 'red', 'bike': 'blue'}.
# Change the 'car' in the copy to 'green' and print both dictionaries.
# Expected Output: Original remains unchanged.
q(3)
original = {'car': 'red', 'bike': 'blue'}
new = original.copy()
new['car'] = 'green'
print("original:", original)
print("copy:", new)

# Q4: Explain (with code) the difference between a shallow copy and a deep copy
# using a nested dictionary. Show the effect of changing an inner list.
q(4)
import copy
nested = {'a': [1, 2], 'b': [3, 4]}
shallow = nested.copy()
deep = copy.deepcopy(nested)
nested['a'].append(99)
print("original:", nested)
print("shallow :", shallow)   
print("deep    :", deep)     


# SECTION 8: Nested Dictionaries 

# Q1: Represent student info with name, age, and a marks dictionary (math, english)
# using nested dictionaries for two students.
q(1)
students = {
    'student1': {'name': 'Rahul', 'age': 16, 'marks': {'math': 90, 'english': 88}},
    'student2': {'name': 'Simran', 'age': 15, 'marks': {'math': 95, 'english': 92}}
}
print(students)

# Q2: Access and print the english marks of 'Rahul' in:
# students = {
#   'Rahul': {'age': 16, 'marks': {'math': 90, 'english': 88}},
#   'Simran': {'age': 15, 'marks': {'math': 95, 'english': 92}}
# }
# Expected Output: 88
q(2)
students = {
    'Rahul': {'age': 16, 'marks': {'math': 90, 'english': 88}},
    'Simran': {'age': 15, 'marks': {'math': 95, 'english': 92}}
}
print(students['Rahul']['marks']['english'])

# Q3: For each student in the above students dictionary, print the name and all subject marks.
q(3)
for name, info in students.items():
    print(name)
    for subject, mark in info['marks'].items():
        print(subject, mark)

# Q4: Add 'science': 93 to 'Simran''s marks in the nested dictionary.
q(4)
students['Simran']['marks']['science'] = 93
print(students['Simran'])