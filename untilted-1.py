#find pow(x,n) without using built in  python and using functions. hanldle negative exponential also
def power(x, n):
    if n < 0:
        if x == 0:
            return "Undefined"
        m = -n
    else:
        m = n 
    result = 1
    i = 0
    while i < m:
        result = result * x
        i = i + 1
    if n < 0:
        return 1 / result
    return result

print(power(2, 3))
print(power(2, -1))
print(power(5, 0))

#2.Capitalize the first letter of each word in a sentence.
#Input:"python is fun and powerful"
def capitalize_words(s):
    result = ""
    new_word = True
    for ch in s:
        if new_word and ch != " ":
            result = result + ch.upper()
            new_word = False
        else:
            result = result + ch
        if ch == " ":
            new_word = True
    return result 

print(capitalize_words("python is fun and powerful"))

#3.reverses the order of words in a sentence
#Input: Hello World Python is fun
#Output:fun is Python World Hello
def reverse_words(s):
    result = ""
    word = ""
    for ch in s + " ":
        if ch == " ":
            if word != "":
                if result == "":
                    result = word
                else:
                    result = word + " " + result 
                word = ""
        else:
            word = word + ch
    return result

print(reverse_words("Hello World Pythin is fun"))