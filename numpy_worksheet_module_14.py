import numpy as np


def q(n):
    print(f"\n--- Q{n} ---")


# Q1: Create a 1D Array
# Story: You want to store the marks of 4 students in one fast array.
# Sample Input: marks = [1, 2, 3, 4]
# Sample Output: [1 2 3 4]
# Tip: Use np.array() on a list.
q(1)
arr = np.array([1, 2, 3, 4])
print(arr)

# Q2: Check the Type and Data Type of an Array
# Story: Before using an array, you want to know what it is and what it stores.
# Sample Input: arr = np.array([1, 2, 3, 4])
# Sample Output:
# <class 'numpy.ndarray'>
# int64
# Tip: Use type() for the array and .dtype for the items inside.
q(2)
arr = np.array([1, 2, 3, 4])
print(type(arr))
print(arr.dtype)

# Q3: All Items Share One Type
# Story: You mix whole numbers and a decimal in one array. What type does NumPy pick?
# Sample Input: arr = np.array([1, 2.5, 3])
# Sample Output:
# [1.  2.5 3. ]
# float64
# Tip: A NumPy array keeps one data type for all its items.
q(3)
arr = np.array([1, 2.5, 3])
print(arr)
print(arr.dtype)

# Q4: Create a 2D Array and Find Its Shape and Dimensions
# Story: A small table has 2 rows and 3 columns of numbers.
# Sample Input: arr2d = [[1, 2, 3], [4, 5, 6]]
# Sample Output:
# (2, 3)
# 2
# Tip: .shape gives rows and columns, .ndim gives the number of dimensions.
q(4)
arr2d = np.array([[1, 2, 3], [4, 5, 6]])
print(arr2d.shape)
print(arr2d.ndim)

# Q5: Create a 3D Array
# Story: Stack small tables together to make a 3D array and check its shape.
# Sample Input: arr3d = [[[1], [2]], [[3], [4]]]
# Sample Output:
# (2, 2, 1)
# 3
# Tip: Each extra pair of brackets adds one dimension.
q(5)
arr3d = np.array([[[1], [2]], [[3], [4]]])
print(arr3d.shape)
print(arr3d.ndim)

# Q6: Index a 1D Array
# Story: Pick the second and the last price from a price list.
# Sample Input: arr = [10, 20, 30, 40]
# Sample Output:
# 20
# 40
# Tip: Indexing starts at 0 and -1 is the last item.
q(6)
arr = np.array([10, 20, 30, 40])
print(arr[1])
print(arr[-1])

# Q7: Slice a 1D Array
# Story: Take only the middle items and also reverse the whole array.
# Sample Input: arr = [10, 20, 30, 40]
# Sample Output:
# [20 30]
# [40 30 20 10]
# Tip: The end index in a slice is not included.
q(7)
arr = np.array([10, 20, 30, 40])
print(arr[1:3])
print(arr[::-1])

# Q8: Index and Slice a 2D Array
# Story: From a table, read one value, one full row and one full column.
# Sample Input: arr2d = [[1, 2, 3], [4, 5, 6]]
# Sample Output:
# 6
# [1 2 3]
# [2 5]
# Tip: Use arr2d[row, column] and : to mean "all".
q(8)
arr2d = np.array([[1, 2, 3], [4, 5, 6]])
print(arr2d[1, 2])
print(arr2d[0])
print(arr2d[:, 1])

# Q9: Reshape an Array
# Story: Turn a table of 2 rows and 3 columns into 3 rows and 2 columns.
# Sample Input: arr = [[1, 2, 3], [4, 5, 6]]
# Sample Output:
# [[1 2]
#  [3 4]
#  [5 6]]
# Tip: reshape() changes the shape without changing the data.
q(9)
arr = np.array([[1, 2, 3], [4, 5, 6]])
reshaped = arr.reshape(3, 2)
print(reshaped)

# Q10: Element-wise Operations
# Story: Add two score lists item by item, then double one of them.
# Sample Input: arr1 = [1, 2, 3], arr2 = [4, 5, 6]
# Sample Output:
# [5 7 9]
# [2 4 6]
# Tip: Operators work on every item at once, no loop needed.
q(10)
arr1 = np.array([1, 2, 3])
arr2 = np.array([4, 5, 6])
print(arr1 + arr2)
print(arr1 * 2)

# Q11: Dot Product
# Story: Find the dot product of two vectors.
# Sample Input: arr1 = [1, 2, 3], arr2 = [4, 5, 6]
# Sample Output: 32
# Tip: Use the @ operator.
q(11)
arr1 = np.array([1, 2, 3])
arr2 = np.array([4, 5, 6])
print(arr1 @ arr2)

# Q12: Universal Functions
# Story: Find the square root and the exponential of every item at once.
# Sample Input: arr = [1, 2, 3]
# Sample Output:
# [1.         1.41421356 1.73205081]
# [ 2.71828183  7.3890561  20.08553692]
# Tip: np.sqrt() and np.exp() work element-wise.
q(12)
arr = np.array([1, 2, 3])
print(np.sqrt(arr))
print(np.exp(arr))

# Q13: Aggregation Functions
# Story: Summarise a table of numbers: total, average, smallest and the biggest of each column.
# Sample Input: arr = [[1, 2, 3], [4, 5, 6]]
# Sample Output:
# 21
# 3.5
# 1
# [4 5 6]
# Tip: axis=0 works down the columns.
q(13)
arr = np.array([[1, 2, 3], [4, 5, 6]])
print(np.sum(arr))
print(np.mean(arr))
print(np.min(arr))
print(np.max(arr, axis=0))

# Q14: Row and Column Totals
# Story: Find the total of each row and the total of each column.
# Sample Input: arr = [[1, 2, 3], [4, 5, 6]]
# Sample Output:
# [ 6 15]
# [5 7 9]
# Tip: axis=1 works across the rows, axis=0 works down the columns.
q(14)
arr = np.array([[1, 2, 3], [4, 5, 6]])
print(np.sum(arr, axis=1))
print(np.sum(arr, axis=0))

# Q15: Broadcasting
# Story: Add a bonus of 10 to every mark, and add a different bonus to each column of a table.
# Sample Input: arr = [1, 2, 3], table = [[1, 2, 3], [4, 5, 6]], bonus = [10, 20, 30]
# Sample Output:
# [11 12 13]
# [[11 22 33]
#  [14 25 36]]
# Tip: NumPy stretches the smaller array to match the bigger one.
q(15)
arr = np.array([1, 2, 3])
print(arr + 10)
table = np.array([[1, 2, 3], [4, 5, 6]])
bonus = np.array([10, 20, 30])
print(table + bonus)

# Q16: Copy vs View
# Story: Change the original array and see which of its two "siblings" changes too.
# Sample Input: arr = [1, 2, 3], then arr[0] = 99
# Sample Output:
# [99  2  3]
# [1 2 3]
# [99  2  3]
# Tip: A copy is independent, a view shares the same data.
q(16)
arr = np.array([1, 2, 3])
copy_arr = arr.copy()
view_arr = arr.view()
arr[0] = 99
print(arr)
print(copy_arr)
print(view_arr)

# Q17: Random Numbers
# Story: Generate random numbers for a 3 x 2 table and check the shape.
# Sample Input: np.random.rand(3, 2)
# Sample Output:
# (3, 2)
# True
# Tip: rand() gives numbers from 0 up to (not including) 1.
q(17)
rand_arr = np.random.rand(3, 2)
print(rand_arr.shape)
print(np.all(rand_arr >= 0) and np.all(rand_arr < 1))

# Q18: Linear Algebra: Inverse and Determinant
# Story: Find the inverse and the determinant of a 2 x 2 matrix.
# Sample Input: matrix = [[1, 2], [3, 4]]
# Sample Output:
# [[-2.   1. ]
#  [ 1.5 -0.5]]
# -2.0
# Tip: Use inv() and det() from numpy.linalg.
q(18)
from numpy.linalg import inv, det

matrix = np.array([[1, 2], [3, 4]])
print(np.round(inv(matrix), 2))
print(round(det(matrix), 2))

# Q19: Save and Load an Array
# Story: Save an array to disk and load it back.
# Sample Input: arr = [1, 2, 3]
# Sample Output: [1 2 3]
# Tip: np.save() writes a .npy file and np.load() reads it.
q(19)
arr = np.array([1, 2, 3])
np.save("myarray.npy", arr)
loaded = np.load("myarray.npy")
print(loaded)

# Q20: Convert Celsius to Fahrenheit for a Whole Array
# Story: Convert a list of temperatures from Celsius to Fahrenheit in one line.
# Sample Input: celsius = [0, 20, 37, 100]
# Sample Output: [ 32.   68.   98.6 212. ]
# Tip: Multiply by 9/5 and add 32 on the whole array.
q(20)
celsius = np.array([0, 20, 37, 100])
fahrenheit = celsius * 9 / 5 + 32
print(fahrenheit)

# Q21: Matrix Multiplication
# Story: Multiply two 2 x 2 matrices using the matrix operator.
# Sample Input: a = [[1, 2], [3, 4]], b = [[5, 6], [7, 8]]
# Sample Output:
# [[19 22]
#  [43 50]]
# Tip: a * b multiplies item by item, a @ b does real matrix multiplication.
q(21)
a = np.array([[1, 2], [3, 4]])
b = np.array([[5, 6], [7, 8]])
print(a @ b)

# Q22: Average of Each Row and Each Column
# Story: A teacher has marks in a table and wants the average of each student and each subject.
# Sample Input: marks = [[1, 2, 3], [4, 5, 6]]
# Sample Output:
# [2. 5.]
# [2.5 3.5 4.5]
# Tip: axis=1 gives one value per row, axis=0 gives one value per column.
q(22)
marks = np.array([[1, 2, 3], [4, 5, 6]])
print(np.mean(marks, axis=1))
print(np.mean(marks, axis=0))