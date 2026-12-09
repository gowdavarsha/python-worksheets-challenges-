import re


def q(n):
    print(f"\n--- Q{n} ---")


# Q1: Find all "ai" in a sentence
# Story: You want to know how many times "ai" shows up in a sentence.
# Sample Input: text = "The rain in Spain"
# Sample Output: ['ai', 'ai']
q(1)
text = "The rain in Spain"
print(re.findall("ai", text))

# Q2: Find the position of the first whitespace
# Story: Where does the first word end?
# Sample Input: text = "The rain in Spain"
# Sample Output: Found at: 3
q(2)
text = "The rain in Spain"
match = re.search(r"\s", text)
if match:
    print("Found at:", match.start())

# Q3: Split a sentence into words
# Story: Break a sentence into separate words.
# Sample Input: text = "The rain in Spain"
# Sample Output: ['The', 'rain', 'in', 'Spain']
q(3)
text = "The rain in Spain"
print(re.split(r"\s", text))

# Q4: Replace every whitespace with a dash
# Story: Turn a sentence into a URL-style slug.
# Sample Input: text = "The rain in Spain"
# Sample Output: The-rain-in-Spain
q(4)
text = "The rain in Spain"
print(re.sub(r"\s", "-", text))

# Q5: Check if a string starts with "The" and ends with "Spain"
# Story: Does the sentence follow the exact start and end rule?
# Sample Input: text = "The rain in Spain"
# Sample Output: Match found
q(5)
text = "The rain in Spain"
if re.search("^The.*Spain$", text):
    print("Match found")
else:
    print("No match")

# Q6: Extract all numbers from a string
# Story: Pull out every number from an order message.
# Sample Input: text = "Order 66 has 3 items and 120 boxes"
# Sample Output: ['66', '3', '120']
q(6)
text = "Order 66 has 3 items and 120 boxes"
print(re.findall(r"\d+", text))

# Q7: Read a Match object
# Story: Find the word starting with S and print where it is.
# Sample Input: text = "The rain in Spain"
# Sample Output:
# (12, 17)
# The rain in Spain
# Spain
q(7)
text = "The rain in Spain"
match = re.search(r"\bS\w+", text)
print(match.span())
print(match.string)
print(match.group())

# Q8: Find characters that are not a, b or c
# Story: Ignore a, b and c and show everything else.
# Sample Input: text = "aabbcxyz"
# Sample Output: ['x', 'y', 'z']
q(8)
text = "aabbcxyz"
print(re.findall(r"[^abc]", text))

# Q9: Ignore case while matching
# Story: Count "python" no matter how it is typed.
# Sample Input: text = "Python PYTHON python"
# Sample Output: 3
q(9)
text = "Python PYTHON python"
print(len(re.findall("python", text, re.I)))

# Q10: Validate a 10 digit phone number
# Story: Check if a phone number has exactly 10 digits.
# Sample Input: phone = "9876543210" and phone = "98765"
# Sample Output:
# Valid
# Invalid
q(10)
for phone in ["9876543210", "98765"]:
    if re.search(r"^\d{10}$", phone):
        print("Valid")
    else:
        print("Invalid")

# Q11: Find all words ending with "ing"
# Story: Find the action words in a sentence.
# Sample Input: text = "I am coding and testing while running"
# Sample Output:
# ['coding', 'testing', 'running']
# 3
q(11)
text = "I am coding and testing while running"
words = re.findall(r"\b\w+ing\b", text)
print(words)
print(len(words))

# Q12: Match one word OR another
# Story: Find every cat or dog in a list of pets.
# Sample Input: text = "cat dog bird cat"
# Sample Output: ['cat', 'dog', 'cat']
q(12)
text = "cat dog bird cat"
print(re.findall(r"cat|dog", text))

# Q13: Find lines that start with "Hello" (multiline)
# Story: Which lines of the message start with Hello?
# Sample Input: text = "Hello Ram\nBye Ram\nHello Sita"
# Sample Output: ['Hello Ram', 'Hello Sita']
q(13)
text = "Hello Ram\nBye Ram\nHello Sita"
print(re.findall(r"^Hello \w+", text, re.M))

# Q14: Make the dot match a newline
# Story: See the difference the re.S flag makes.
# Sample Input: text = "a\nb", pattern = "a.b"
# Sample Output:
# None
# Match found
q(14)
text = "a\nb"
print(re.search("a.b", text))
if re.search("a.b", text, re.S):
    print("Match found")

# Q15: Match an optional character (?)
# Story: Find both spellings, color and colour.
# Sample Input: text = "color colour"
# Sample Output: ['color', 'colour']
q(15)
text = "color colour"
print(re.findall(r"colou?r", text))

# Q16: Group a pattern with ()
# Story: Split a range into its start and end numbers.
# Sample Input: text = "Range 10-20"
# Sample Output:
# 10
# 20
q(16)
text = "Range 10-20"
match = re.search(r"(\d+)-(\d+)", text)
print(match.group(1))
print(match.group(2))

# Q17: Write a pattern with comments using re.X
# Story: Validate a phone number like 555-1234 with a readable pattern.
# Sample Input: phone = "555-1234"
# Sample Output: Match found
q(17)
phone = "555-1234"
pattern = r"""
    ^\d{3}    # first 3 digits
    -         # dash
    \d{4}$    # last 4 digits
"""
if re.search(pattern, phone, re.X):
    print("Match found")

# Q18: Match at the start and end of a string (\A and \Z)
# Story: Does the text begin with The and end with Spain?
# Sample Input: text = "The rain in Spain"
# Sample Output:
# Match found
# Match found
q(18)
text = "The rain in Spain"
if re.search(r"\AThe", text):
    print("Match found")
if re.search(r"Spain\Z", text):
    print("Match found")

# Q19: Find all non-word characters (\W)
# Story: Spot every symbol in an expression.
# Sample Input: text = "a+b=c"
# Sample Output: ['+', '=']
q(19)
text = "a+b=c"
print(re.findall(r"\W", text))

# Q20: search() vs match()
# Story: match() only checks the beginning, search() looks everywhere.
# Sample Input: text = "The rain in Spain", pattern = "rain"
# Sample Output:
# None
# rain
q(20)
text = "The rain in Spain"
print(re.match("rain", text))
print(re.search("rain", text).group())