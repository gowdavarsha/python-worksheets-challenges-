import random
import re


def q(n):
    print(f"\n--- Q{n} ---")


# 31. Convert Snake Case to Pascal Case
# Explanation: Change a snake_case string (words separated by underscores) into PascalCase
# (words start with uppercase, no underscores).
# Input: "my_variable_name"
# Expected Output: "MyVariableName"
q(31)
s = "my_variable_name"
result = ""
for word in s.split("_"):
    result += word.capitalize()
print(result)


# 32. Find the Position of a Character in the k-th Word
# Explanation: Given a list of strings, find the position of a specific character in the k-th word.
# Input: List = ["hello", "world"], k = 2, char = "r"
# Expected Output: Position: 2
q(32)
words = ["hello", "world"]
k = 2
char = "r"
print("Position:", words[k - 1].find(char))


# 33. Mirror Image of a String
# Explanation: Reverse the string as if viewing in a mirror.
# Input: "abcd"
# Expected Output: "dcba"
q(33)
s = "abcd"
print(s[::-1])


# 34. Replace Multiple Words at Once
# Explanation: Simultaneously replace several different words in a string with new ones.
# Input: String = "I like apples and bananas.", Replace: {"apples": "oranges", "bananas": "grapes"}
# Expected Output: "I like oranges and grapes."
q(34)
s = "I like apples and bananas."
replace = {"apples": "oranges", "bananas": "grapes"}
pattern = "|".join(replace)
print(re.sub(pattern, lambda m: replace[m.group()], s))


# 35. Remove Punctuation from a String
# Explanation: Remove all punctuation marks, keeping only letters, digits, and spaces.
# Input: "Hello, world! How are you?"
# Expected Output: "Hello world How are you"
q(35)
s = "Hello, world! How are you?"
result = ""
for ch in s:
    if ch.isalnum() or ch == " ":
        result += ch
print(result)


# 36. Check if Two Strings are Rotationally Equivalent
# Explanation: Check if one string can be rotated (circularly shifted) to match the other.
# Input: "abcde", "cdeab"
# Expected Output: Rotationally equivalent: Yes
q(36)
a = "abcde"
b = "cdeab"
equivalent = len(a) == len(b) and b in a + a
print("Rotationally equivalent:", "Yes" if equivalent else "No")


# 37. Generate a Random Binary String
# Explanation: Create a string of a given length containing only random 0s and 1s.
# Input: Length = 8
# Expected Output: e.g., "10101001"
q(37)
length = 8
result = ""
for i in range(length):
    result += random.choice("01")
print(result)


# 38. Reverse Sort a String
# Explanation: Sort the characters of the string in descending order.
# Input: "python"
# Expected Output: "ytponh"
q(38)
s = "python"
print("".join(sorted(s, reverse=True)))


# 39. Validate a Password String
# Explanation: Check if a password meets certain conditions (length, special characters, etc.).
# Input: "MyPass123@"
# Expected Output: Valid password: Yes
q(39)
password = "MyPass123@"
has_upper = False
has_lower = False
has_digit = False
has_special = False
for ch in password:
    if ch.isupper():
        has_upper = True
    elif ch.islower():
        has_lower = True
    elif ch.isdigit():
        has_digit = True
    else:
        has_special = True
valid = len(password) >= 8 and has_upper and has_lower and has_digit and has_special
print("Valid password:", "Yes" if valid else "No")


# 40. Pad a String with Characters
# Explanation: Add extra characters (like *, space, or 0) to the left or right of a string
# to reach a desired length.
# Input: "cat", Length = 6, Pad char = "*"
# Expected Output: "***cat"
q(40)
s = "cat"
length = 6
pad = "*"
print(s.rjust(length, pad))


# 41. Print Superscript and Subscript in String Output
# Explanation: Show part of the string as superscript or subscript, for math or scientific notation.
# Input: "E = mc2" (display 2 as superscript)
# Expected Output: "E = mc²"
q(41)
superscript = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")
subscript = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")
s = "E = mc2"
print(s[:-1] + s[-1].translate(superscript))
print("H" + "2".translate(subscript) + "O")


# 42. Check for Pangram
# Explanation: Verify if a string contains every letter of the alphabet at least once.
# Input: "The quick brown fox jumps over the lazy dog"
# Expected Output: Is pangram: Yes
q(42)
s = "The quick brown fox jumps over the lazy dog"
alphabet = set("abcdefghijklmnopqrstuvwxyz")
print("Is pangram:", "Yes" if alphabet <= set(s.lower()) else "No")


# 43. Sort List of Dates Given as Strings
# Explanation: Sort dates given as strings in chronological order.
# Input: ["2021-05-21", "2019-01-12", "2020-12-15"]
# Expected Output: ['2019-01-12', '2020-12-15', '2021-05-21']
q(43)
dates = ["2021-05-21", "2019-01-12", "2020-12-15"]
print(sorted(dates))


# 44. Split String into Groups of n Characters
# Explanation: Divide a string into equal-sized chunks.
# Input: "abcdefgh", n = 3
# Expected Output: ['abc', 'def', 'gh']
q(44)
s = "abcdefgh"
n = 3
chunks = []
for i in range(0, len(s), n):
    chunks.append(s[i:i + n])
print(chunks)


# 45. Extract Indices of Substring Matches
# Explanation: Find all starting positions of a substring in a string.
# Input: String = "abracadabra", Substring = "abra"
# Expected Output: [0, 7]
q(45)
s = "abracadabra"
sub = "abra"
positions = []
start = s.find(sub)
while start != -1:
    positions.append(start)
    start = s.find(sub, start + 1)
print(positions)


# 46. Remove After a Substring
# Explanation: Remove everything after a given substring in a string.
# Input: String = "abcdeFGhiJK", Substring = "FG"
# Expected Output: "abcdeFG"
q(46)
s = "abcdeFGhiJK"
sub = "FG"
print(s[:s.find(sub) + len(sub)])


# 47. Remove Redundant Substrings from a List
# Explanation: From a list of strings, remove repeated substring patterns.
# Input: ["hellohello", "world", "testtesttest"]
# Expected Output: ["hello", "world", "test"]
q(47)
words = ["hellohello", "world", "testtesttest"]
result = []
for w in words:
    for i in range(1, len(w) + 1):
        if len(w) % i == 0 and w[:i] * (len(w) // i) == w:
            result.append(w[:i])
            break
print(result)


# 48. Filter Strings with a Combination of k Substrings
# Explanation: From a list, select only the strings that contain all of a set of k substrings.
# Input: List = ["applebanana", "apple", "banana", "applebananacherry"], Substrings = ["apple", "banana"]
# Expected Output: ["applebanana", "applebananacherry"]
q(48)
items = ["applebanana", "apple", "banana", "applebananacherry"]
subs = ["apple", "banana"]
print([w for w in items if all(sub in w for sub in subs)])