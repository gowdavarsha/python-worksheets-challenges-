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


# 16. Detect URLs Within a String
# Explanation: Extract all URLs from the string.
# Input: "Check this link: https://openai.com and http://github.com"
# Expected Output: URLs found: ['https://openai.com', 'http://github.com']
q(16)
s = "Check this link: https://openai.com and http://github.com"
print("URLs found:", re.findall(r"https?://\S+", s))


# 17. Execute Code Stored in a String
# Explanation: Run the code present in the string (useful but risky if input is untrusted).
# Input: "print(5+2)"
# Expected Output: 7
q(17)
code = "print(5+2)"
exec(code)


# 18. Print the Middle Character of a String
# Explanation: Display the character(s) at the center of the string.
# Input: "python"
# Expected Output: Middle character: 't' and 'h'
q(18)
s = "python"
mid = len(s) // 2
if len(s) % 2 == 0:
    print(f"Middle character: '{s[mid - 1]}' and '{s[mid]}'")
else:
    print(f"Middle character: '{s[mid]}'")


# 19. Convert Integer to String and Vice Versa
# Explanation: Change a number to a string, and a string of digits to an integer.
# Input: Integer = 123, String = "456"
# Expected Output:
# Integer to string: '123'
# String to integer: 456
q(19)
num = 123
text = "456"
print("Integer to string:", repr(str(num)))
print("String to integer:", int(text))


# 20. Split a String into a List of Characters
# Explanation: Break the string into individual characters.
# Input: "dog"
# Expected Output: ['d', 'o', 'g']
q(20)
s = "dog"
print(list(s))


# 21. Convert a List or Tuple of Characters to a String
# Explanation: Combine list/tuple elements into a single string.
# Input: ['p', 'y', 't', 'h', 'o', 'n']
# Expected Output: "python"
q(21)
chars = ['p', 'y', 't', 'h', 'o', 'n']
print("".join(chars))


# 22. Sort a List of Strings Alphabetically
# Explanation: Arrange the list of strings in lexicographical order.
# Input: ["pear", "apple", "banana"]
# Expected Output: ['apple', 'banana', 'pear']
q(22)
fruits = ["pear", "apple", "banana"]
print(sorted(fruits))


# 23. Convert a String to a Set (Unique Characters)
# Explanation: Keep only unique characters from the string.
# Input: "balloon"
# Expected Output: {'b', 'a', 'l', 'o', 'n'}
q(23)
s = "balloon"
print(set(s))


# 24. Generate All Valid IP Addresses from a String
# Explanation: Given a string of digits, form all possible valid IP addresses.
# Input: "25525511135"
# Expected Output: ['255.255.11.135', '255.255.111.35']
q(24)
s = "25525511135"
ips = []
for i in range(1, 4):
    for j in range(1, 4):
        for k in range(1, 4):
            l = len(s) - i - j - k
            if 1 <= l <= 3:
                parts = [s[:i], s[i:i + j], s[i + j:i + j + k], s[i + j + k:]]
                valid = True
                for p in parts:
                    if int(p) > 255 or str(int(p)) != p:
                        valid = False
                if valid:
                    ips.append(".".join(parts))
print(ips)


# 25. Convert Numeric Words to Actual Numbers
# Explanation: Replace words like 'one', 'two' with their numeric equivalents.
# Input: "I have one apple and two oranges."
# Expected Output: "I have 1 apple and 2 oranges."
q(25)
s = "I have one apple and two oranges."
nums = {"zero": "0", "one": "1", "two": "2", "three": "3", "four": "4",
        "five": "5", "six": "6", "seven": "7", "eight": "8", "nine": "9", "ten": "10"}
result = []
for w in s.split():
    core = w.strip(".,!?")
    if core.lower() in nums:
        w = w.replace(core, nums[core.lower()])
    result.append(w)
print(" ".join(result))


# 26. Find the Location of a Word in a String
# Explanation: Find the index where a word first appears in the string.
# Input: String = "welcome to python", Word = "python"
# Expected Output: Position: 11
q(26)
s = "welcome to python"
word = "python"
print("Position:", s.find(word))


# 27. Frequency of Consecutive Characters
# Explanation: Count how many times each character repeats in sequence.
# Input: "aabccddd"
# Expected Output: {'a': 2, 'b': 1, 'c': 2, 'd': 3}
q(27)
s = "aabccddd"
freq = {}
i = 0
while i < len(s):
    j = i
    while j < len(s) and s[j] == s[i]:
        j += 1
    freq[s[i]] = j - i
    i = j
print(freq)


# 28. Rotate a String by k Positions
# Explanation: Shift characters in the string to the right by k positions.
# Input: String = "hello", k = 2
# Expected Output: "lohel"
q(28)
s = "hello"
k = 2 % len(s)
print(s[-k:] + s[:-k])


# 29. Minimum Rotations to Get the Original String
# Explanation: Count the rotations needed for a string to return to its original form.
# Input: "abcde"
# Expected Output: 5
q(29)
s = "abcde"
for i in range(1, len(s) + 1):
    if s[i:] + s[:i] == s:
        print(i)
        break


# 30. Count Frequency of Words in String (Short Form)
# Explanation: Show how many times each word appears.
# Input: "apple apple orange"
# Expected Output: {'apple': 2, 'orange': 1}
q(30)
s = "apple apple orange"
freq = {}
for w in s.split():
    freq[w] = freq.get(w, 0) + 1
print(freq)
