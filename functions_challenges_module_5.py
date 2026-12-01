def q(n):
    print(f"\n--- Q{n} ---")


# 1. Write a function deep_sum(lst) that takes a nested list of integers (arbitrary levels of nesting)
# and returns the total sum of all integers.
# Sample data: deep_sum([1, [2, [3, 4], 5], 6])
# Expected output: 21
q(1)
def deep_sum(lst):
    total = 0
    for item in lst:
        if isinstance(item, list):
            total += deep_sum(item)
        else:
            total += item
    return total

print(deep_sum([1, [2, [3, 4], 5], 6]))


# 2. Write a function find_duplicates(lst) that returns a list of all elements that appear more than once
# in the input list. The result should contain no duplicates and preserve the order of their first appearance.
# Sample data: find_duplicates([4, 2, 4, 5, 2, 3, 4])
# Expected output: [4, 2]
q(2)
def find_duplicates(lst):
    counts = {}
    for item in lst:
        counts[item] = counts.get(item, 0) + 1
    return [item for item, c in counts.items() if c > 1]

print(find_duplicates([4, 2, 4, 5, 2, 3, 4]))


# 3. Implement a function permutations(s) that returns all unique permutations of a given string s.
# The result should be a list of strings.
# Sample data: permutations("abc")
# Expected output: ['abc', 'acb', 'bac', 'bca', 'cab', 'cba']
q(3)
def permutations(s):
    if len(s) <= 1:
        return [s]
    result = []
    for i, ch in enumerate(s):
        for p in permutations(s[:i] + s[i + 1:]):
            if ch + p not in result:
                result.append(ch + p)
    return result

print(permutations("abc"))


# 4. Write a recursive function flatten_dict(d, parent_key='', sep='_') that takes a nested dictionary
# and flattens it, so that the result is a single-level dictionary with keys as the path joined by sep.
# Sample data: flatten_dict({'a': 1, 'b': {'c': 2, 'd': {'e': 3}}})
# Expected output: {'a': 1, 'b_c': 2, 'b_d_e': 3}
q(4)
def flatten_dict(d, parent_key='', sep='_'):
    items = {}
    for key, value in d.items():
        new_key = parent_key + sep + key if parent_key else key
        if isinstance(value, dict):
            items.update(flatten_dict(value, new_key, sep))
        else:
            items[new_key] = value
    return items

print(flatten_dict({'a': 1, 'b': {'c': 2, 'd': {'e': 3}}}))