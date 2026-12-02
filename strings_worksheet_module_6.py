import random
import re
import string
from itertools import permutations


def q(n):
    print(f"\n--- Q{n} ---")


# 1. Check if a String is a Palindrome or Symmetrical
# Explanation: A palindrome reads the same forwards and backwards (e.g., "madam").
# A symmetrical string has matching halves.
# Input: "madam"
# Expected Output:
# Palindrome: Yes
# Symmetrical: Yes
q(1)
s = "madam"
print("Palindrome:", "Yes" if s == s[::-1] else "No")
half = len(s) // 2
if len(s) % 2 == 0:
    first, second = s[:half], s[half:]
else:
    first, second = s[:half], s[half + 1:]
print("Symmetrical:", "Yes" if first == second else "No")


# 2. Find the Length of a String
# Explanation: Count the total characters (including spaces) in a string.
# Input: "hello world"
# Expected Output: Length: 11
q(2)
s = "hello world"
print("Length:", len(s))


# 3. Reverse Words in a String
# Explanation: Reverse the order of words in a sentence, not the letters.
# Input: "I love Python"
# Expected Output: "Python love I"
q(3)
s = "I love Python"
print(" ".join(s.split()[::-1]))


# 4. Remove the i-th Character from a String
# Explanation: Remove the character at a given index in a string (starting from 0).
# Input: String = "Python", i = 2
# Expected Output: "Pythn"
q(4)
s = "Python"
i = 2
print(s[:i] + s[i + 1:])


# 5. Count Vowels in a String Using Sets
# Explanation: Find how many vowels (a, e, i, o, u) are in the string, using sets for efficiency.
# Input: "education"
# Expected Output: Vowels Count: 5
q(5)
s = "education"
vowels = set("aeiou")
count = 0
for ch in s:
    if ch in vowels:
        count += 1
print("Vowels Count:", count)


# 6. Eliminate Duplicate Characters from a String
# Explanation: Create a new string containing only the first occurrence of each character.
# Input: "programming"
# Expected Output: "progamin"
q(6)
s = "programming"
result = ""
for ch in s:
    if ch not in result:
        result += ch
print(result)


# 7. Identify the Least Frequent Character in a String
# Explanation: Find the character(s) that occur(s) the fewest times in a string.
# Input: "statistics"
# Expected Output: Least frequent character: 'a'
q(7)
s = "statistics"
freq = {}
for ch in s:
    freq[ch] = freq.get(ch, 0) + 1
least = min(freq, key=freq.get)
print(f"Least frequent character: '{least}'")


# 8. Find the Maximum Frequency Character
# Explanation: Determine which character appears most frequently in the string.
# Input: "banana"
# Expected Output: Maximum frequency character: 'a'
q(8)
s = "banana"
freq = {}
for ch in s:
    freq[ch] = freq.get(ch, 0) + 1
most = max(freq, key=freq.get)
print(f"Maximum frequency character: '{most}'")


# 9. Check if a String Contains Special Characters
# Explanation: Check if the string contains characters other than letters or numbers.
# Input: "Hello@123"
# Expected Output: Contains special character: Yes
q(9)
s = "Hello@123"
special = False
for ch in s:
    if not ch.isalnum():
        special = True
        break
print("Contains special character:", "Yes" if special else "No")


# 10. Generate Random Strings Until a Target String is Formed
# Explanation: Keep generating random strings until you produce the target string.
# Input: Target = "abc"
# Expected Output: Randomly generated 'abc' after N attempts (N will vary)
q(10)
target = "abc"
attempts = 0
while True:
    attempts += 1
    guess = "".join(random.choices(string.ascii_lowercase, k=len(target)))
    if guess == target:
        break
print(f"Randomly generated '{target}' after {attempts} attempts")


# 11. Check If a String is a Binary String
# Explanation: Test if the string contains only '0' and '1'.
# Input: "101101"
# Expected Output: Is binary string: Yes
q(11)
s = "101101"
print("Is binary string:", "Yes" if set(s) <= {"0", "1"} else "No")


# 12. Find Close Matches for a String in a List
# Explanation: Find list entries that are similar to the given word (helpful for typo correction).
# Input: Target = "apple", List = ["apply", "apples", "ape", "maple"]
# Expected Output: Close matches: ['apply', 'apples']
q(12)
def is_close(a, b):
    if abs(len(a) - len(b)) > 1:
        return False
    if len(a) == len(b):
        diff = 0
        for x, y in zip(a, b):
            if x != y:
                diff += 1
        return diff <= 1
    if len(a) < len(b):
        a, b = b, a
    for i in range(len(a)):
        if a[:i] + a[i + 1:] == b:
            return True
    return False

target = "apple"
words = ["apply", "apples", "ape", "maple"]
print("Close matches:", [w for w in words if is_close(target, w)])


# 13. Find Uncommon Words Between Two Strings
# Explanation: List words present in only one of the two strings.
# Input: "red blue green", "blue yellow red"
# Expected Output: Uncommon words: ['green', 'yellow']
q(13)
s1 = "red blue green"
s2 = "blue yellow red"
w1 = s1.split()
w2 = s2.split()
uncommon = [w for w in w1 if w not in w2] + [w for w in w2 if w not in w1]
print("Uncommon words:", uncommon)


# 14. Swap Commas and Dots in a String
# Explanation: Replace commas with dots and dots with commas.
# Input: "23,45.89,78.90"
# Expected Output: "23.45,89.78,90"
q(14)
s = "23,45.89,78.90"
print(s.translate(str.maketrans(",.", ".,")))


# 15. Generate All Permutations of a String
# Explanation: List all possible ways to rearrange the characters.
# Input: "abc"
# Expected Output: ['abc', 'acb', 'bac', 'bca', 'cab', 'cba']
q(15)
s = "abc"
print([("".join(p)) for p in permutations(s)])
