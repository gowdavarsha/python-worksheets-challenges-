def q(n):
    print(f"\n--- Q{n} ---")


# 1. List Creation and Indexing
# - Create a list named fruits containing "apple", "banana", and "cherry".
# - Print the second item in the list.
# - Change the value from "banana" to "kiwi".
# - Print the updated list.
# - Determine the length of the list.
q(1)
fruits = ["apple", "banana", "cherry"]
print(fruits[1])
fruits[1] = "kiwi"
print(fruits)
print(len(fruits))


# 2. Adding and Removing Items
# - Append "orange" to the fruits list.
# - Insert "mango" at the second position.
# - Remove "apple" from the list.
# - Use the pop() method to remove the last item.
# - Clear the entire list.
q(2)
fruits = ["apple", "banana", "cherry"]
fruits.append("orange")
print(fruits)
fruits.insert(1, "mango")
print(fruits)
fruits.remove("apple")
print(fruits)
removed = fruits.pop()
print("Popped:", removed)
print(fruits)
fruits.clear()
print(fruits)


# 3. Looping Through Lists
# - Create a list of numbers from 1 to 5.
# - Use a for loop to print each number.
# - Use a while loop to print each number.
# - Use list comprehension to create a new list with each number squared.
q(3)
numbers = [1, 2, 3, 4, 5]
for n in numbers:
    print(n)
i = 0
while i < len(numbers):
    print(numbers[i])
    i += 1
squares = [n ** 2 for n in numbers]
print(squares)


# 4. List Comprehension
# - Create a list of fruits: "apple", "banana", "cherry", "kiwi", "mango".
# - Use list comprehension to create a new list containing fruits with the letter "a".
# - Convert all fruit names to uppercase using list comprehension.
# - Replace "banana" with "orange" using list comprehension.
q(4)
fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
with_a = [f for f in fruits if "a" in f]
print(with_a)
upper = [f.upper() for f in fruits]
print(upper)
replaced = ["orange" if f == "banana" else f for f in fruits]
print(replaced)


# 5. Sorting and Copying Lists
# - Create a list of numbers: [3, 1, 4, 2, 5].
# - Sort the list in ascending order.
# - Sort the list in descending order.
# - Copy the sorted list to a new list.
# - Print both lists to verify they are separate copies.
q(5)
numbers = [3, 1, 4, 2, 5]
numbers.sort()
print(numbers)
numbers.sort(reverse=True)
print(numbers)
copied = numbers.copy()
copied.append(99)
print(numbers)
print(copied)


# 6. Joining and Extending Lists
# - Create two lists: list1 = ["a", "b", "c"] and list2 = [1, 2, 3].
# - Concatenate the two lists into a new list.
# - Use the extend() method to add list2 to list1.
# - Print the final lists.
q(6)
list1 = ["a", "b", "c"]
list2 = [1, 2, 3]
joined = list1 + list2
print(joined)
list1.extend(list2)
print(list1)
print(list2)


# 7. List Methods Practice
# - Create a list: colors = ["red", "green", "blue", "green"].
# - Use the count() method to find how many times "green" appears.
# - Use the index() method to find the position of "blue".
# - Reverse the list using the reverse() method.
# - Clear the list using the clear() method.
q(7)
colors = ["red", "green", "blue", "green"]
print(colors.count("green"))
print(colors.index("blue"))
colors.reverse()
print(colors)
colors.clear()
print(colors)