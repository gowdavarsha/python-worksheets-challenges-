from itertools import combinations
from collections import Counter


def q(n):
    print(f"\n--- Q{n} ---")


# Q1: Find the size of a Set in Python
# Story: You have a bag of unique toys. How many toys do you have?
# Sample Input: bag = {"ball", "car", "puzzle", "car", "yo-yo"}
# Sample Output: 4
# Tip: Remember, sets only keep one of each thing!
q(1)
bag = {"ball", "car", "puzzle", "car", "yo-yo"}
print(len(bag))

# Q2: Iterate over a set in Python
# Story: You want to see every animal in your mini zoo, but the order doesn't matter.
# Sample Input: animals = {"lion", "tiger", "bear"}
# Tip: The order may change every time. When is this helpful?
q(2)
animals = {"lion", "tiger", "bear"}
for animal in animals:
    print(animal)

# Q3: Python - Maximum and Minimum in a Set
# Story: You played some games. What's your best and worst score?
# Sample Input: scores = {3, 7, 10, 2, 9}
# Sample Output:
# Max: 10
# Min: 2
# Tip: What Python functions can help you find biggest and smallest?
q(3)
scores = {3, 7, 10, 2, 9}
print("Max:", max(scores))
print("Min:", min(scores))

# Q4: Python - Remove items from Set
# Story: You want to take out an old toy from your toy box.
# Sample Input: toys = {"robot", "car", "doll"}  # remove "doll"
# Sample Output: {"robot", "car"}
# Tip: What's the difference between remove and discard if the item isn't there?
q(4)
toys = {"robot", "car", "doll"}
toys.remove("doll")
print(toys)

# Q5: Python - Check if two lists have at-least one element common
# Story: You and your friend want to see if you both like any of the same cartoons.
# Sample Input: my_favs = ["Tom", "Jerry", "Ben 10"], friend_favs = ["Powerpuff", "Jerry", "Scooby"]
# Sample Output: Yes! "Jerry" is common.
# Tip: Which set operation shows what you both like?
q(5)
my_favs = ["Tom", "Jerry", "Ben 10"]
friend_favs = ["Powerpuff", "Jerry", "Scooby"]
common = set(my_favs) & set(friend_favs)
if common:
    for item in common:
        print(f'Yes! "{item}" is common.')
else:
    print("No common cartoons.")

# Q6: Python program to find common elements in three lists using sets
# Story: Three friends want to pick a movie everyone likes. Which ones do they all like?
# Sample Input: a = ["Toy Story", "Frozen", "Moana"], b = ["Moana", "Coco", "Frozen"], c = ["Frozen", "Moana", "Up"]
# Sample Output: ["Frozen", "Moana"]
# Tip: Can you use set.intersection for this?
q(6)
a = ["Toy Story", "Frozen", "Moana"]
b = ["Moana", "Coco", "Frozen"]
c = ["Frozen", "Moana", "Up"]
print(list(set(a).intersection(b, c)))

# Q7: Python - Find missing and additional values in two lists
# Story: You compared last week's and this week's homework lists. What's missing and what's new?
# Sample Input: old_hw = ["math", "science", "art"], new_hw = ["math", "history", "science"]
# Sample Output:
# Missing: art
# Additional: history
# Tip: What set difference shows what you forgot?
q(7)
old_hw = ["math", "science", "art"]
new_hw = ["math", "history", "science"]
print("Missing:", ", ".join(set(old_hw) - set(new_hw)))
print("Additional:", ", ".join(set(new_hw) - set(old_hw)))

# Q8: Python program to find the difference between two lists
# Story: What games do you want to play this week that you didn't play last week?
# Sample Input: last_week = ["hide", "seek", "tag"], this_week = ["hide", "seek", "jump", "run"]
# Sample Output: ["jump", "run"]
# Tip: Use set subtraction: A - B!
q(8)
last_week = ["hide", "seek", "tag"]
this_week = ["hide", "seek", "jump", "run"]
print(list(set(this_week) - set(last_week)))

# Q9: Python Set difference to find lost element from a duplicated array
# Story: You had four marbles yesterday, now one is missing. Which one?
# Sample Input: yesterday = [1, 2, 3, 4], today = [1, 4, 2]
# Sample Output: 3
# Tip: What does set(yesterday) - set(today) give you?
q(9)
yesterday = [1, 2, 3, 4]
today = [1, 4, 2]
print((set(yesterday) - set(today)).pop())

# Q10: Python program to count number of vowels using sets in given string
# Story: You want to count the vowels in your secret code message.
# Sample Input: msg = "hello world"
# Sample Output: 3
# Tip: Vowels can be put in a set for quick checking!
q(10)
msg = "hello world"
vowels = {'a', 'e', 'i', 'o', 'u'}
count = 0
for ch in msg:
    if ch in vowels:
        count += 1
print(count)

# Q11: Concatenated string with uncommon characters in Python
# Story: You and your friend invent two words. Make a mashup with only letters not shared by both.
# Sample Input: word1 = "apple", word2 = "orange"
# Sample Output: "plrgn"
# Tip: What does set(word1) ^ set(word2) do?
# NOTE: the sample output skips 'o', which is also uncommon. This keeps every uncommon letter once.
q(11)
word1 = "apple"
word2 = "orange"
uncommon = set(word1) ^ set(word2)
result = ""
for ch in word1 + word2:
    if ch in uncommon and ch not in result:
        result += ch
print(result)

# Q12: Python - Program to accept the strings which contains all vowels
# Story: Find all words that have a, e, i, o, and u!
# Sample Input: words = ["education", "python", "sequoia"]
# Sample Output: ["education", "sequoia"]
# Tip: Can you check if the set of vowels is inside your word's letters?
q(12)
words = ["education", "python", "sequoia"]
vowels = set("aeiou")
result = []
for w in words:
    if vowels.issubset(set(w)):
        result.append(w)
print(result)

# Q13: Python - Check if a given string is binary string or not
# Story: Is your note just 0s and 1s?
# Sample Input: note = "101010"
# Sample Output: Yes
# Sample Input: note = "1201"
# Sample Output: No
# Tip: What does set(note) show you?
q(13)
for note in ["101010", "1201"]:
    if set(note).issubset({'0', '1'}):
        print("Yes")
    else:
        print("No")

# Q14: Python set to check if string is pangram
# Story: Does your sentence use every letter in the alphabet?
# Sample Input: sentence = "The quick brown fox jumps over a lazy dog"
# Sample Output: Yes
# Tip: Compare set of your letters with the alphabet set!
q(14)
sentence = "The quick brown fox jumps over a lazy dog"
alphabet = set("abcdefghijklmnopqrstuvwxyz")
if alphabet.issubset(set(sentence.lower())):
    print("Yes")
else:
    print("No")

# Q15: Python Set - Pairs of complete strings in two sets
# Story: Pick a word from each basket to make a pair that covers all 26 letters!
# Sample Input: A = {"abc", "defg", "xyz"}, B = {"mnopq", "rstuv", "wxyz"}
# Tip: Try making pairs and see if all alphabet letters are used together.
q(15)
A = {"abc", "defg", "xyz"}
B = {"mnopq", "rstuv", "wxyz"}
alphabet = set("abcdefghijklmnopqrstuvwxyz")
found = False
for x in A:
    for y in B:
        if set(x + y) == alphabet:
            print((x, y))
            found = True
if not found:
    print("No complete pairs")

# Q16: Python program to check whether a given string is Heterogram or not
# Story: Does your word have only different letters, no repeats?
# Sample Input: word = "lamp"
# Sample Output: Yes
# Sample Input: word = "hello"
# Sample Output: No
# Tip: Compare len(set(word)) and len(word).
q(16)
for word in ["lamp", "hello"]:
    if len(set(word)) == len(word):
        print("Yes")
    else:
        print("No")

# Q17: Python program to convert Set into Tuple and Tuple into Set
# Story: You line up your toys (tuple - order matters), then put them in a toy box (set - order doesn't matter).
# Sample Input: toys_set = {"teddy", "robot", "ball"}
# Sample Output: ("teddy", "robot", "ball")
# Tip: What changes when you go from set to tuple and back?
q(17)
toys_set = {"teddy", "robot", "ball"}
toys_tuple = tuple(toys_set)
print(toys_tuple)
print(set(toys_tuple))

# Q18: Python program to convert set into a list
# Story: You pour your collection of badges (set) out into a row (list) to show your friends.
# Sample Input: badges = {"star", "moon", "heart"}
# Sample Output: ["star", "moon", "heart"]
# Tip: Does the list always come out in the same order?
q(18)
badges = {"star", "moon", "heart"}
print(list(badges))

# Q19: Python program to convert Set to String
# Story: You turn your collection of letters into a cool code word.
# Sample Input: letters = {"A", "B", "C"}
# Sample Output: "BAC"
# Tip: Set has no order - how can you make it alphabetical?
q(19)
letters = {"A", "B", "C"}
print("".join(sorted(letters)))

# Q20: Python program to convert String to Set
# Story: Find all different letters in your name!
# Sample Input: myname = "samantha"
# Sample Output: {'s', 'a', 'm', 'n', 't', 'h'}
# Tip: It's a fast way to spot repeated letters.
q(20)
myname = "samantha"
print(set(myname))

# Q21: Python - Convert a set into dictionary
# Story: Give each pet a number for your pet show.
# Sample Input: pets = {"dog", "cat", "fish"}
# Sample Output: {'dog': 0, 'cat': 1, 'fish': 2}
# Tip: Try using enumerate() to give each item a number.
q(21)
pets = {"dog", "cat", "fish"}
pet_dict = {}
for i, pet in enumerate(pets):
    pet_dict[pet] = i
print(pet_dict)

# Q22: Python program to find union of n arrays
# Story: Collect favorite colors from all your classmates - what are all the colors?
# Sample Input: friends_colors = [["red", "blue"], ["green", "red"], ["yellow", "blue"]]
# Sample Output: {'red', 'blue', 'green', 'yellow'}
# Tip: What happens if someone likes the same color twice?
q(22)
friends_colors = [["red", "blue"], ["green", "red"], ["yellow", "blue"]]
all_colors = set()
for colors in friends_colors:
    all_colors = all_colors | set(colors)
print(all_colors)

# Q23: Python - Intersection of two lists
# Story: Which stickers do you and your friend both have?
# Sample Input: mine = ["dino", "star", "moon"], yours = ["star", "rocket", "moon"]
# Sample Output: {"star", "moon"}
# Tip: How is this different if you use a list instead of a set?
q(23)
mine = ["dino", "star", "moon"]
yours = ["star", "rocket", "moon"]
print(set(mine) & set(yours))

# Q24: Python program to get all subsets of given size of a set
# Story: How many different teams of 3 can you make from 5 kids?
# Sample Input: kids = {"Amy", "Bob", "Cara", "Dan", "Eva"}, size = 3
# Sample Output: ("Amy", "Bob", "Cara")  # one possible team
# Tip: Which Python library helps you make all teams?
q(24)
kids = {"Amy", "Bob", "Cara", "Dan", "Eva"}
size = 3
for team in combinations(sorted(kids), size):
    print(team)

# Q25: Python - Minimum number of subsets with distinct elements using Counter
# Story: You have lots of marbles. How many bags do you need so that no bag has two marbles of the same color?
# Sample Input: marbles = ["red", "blue", "red", "green", "blue", "red"]
# Sample Output: 3
# Tip: The most common color
q(25)
marbles = ["red", "blue", "red", "green", "blue", "red"]
print(max(Counter(marbles).values()))
