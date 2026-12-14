import numpy as np


def q(n):
    print(f"\n--- Q{n} ---")


# Q1: Create a 1D Array
# Story: You want to store the marks of 4 students in one fast array.
# Sample Input: marks = [1, 2, 3, 4]
# Sample Output: [1 2 3 4]
q(1)
arr = np.array([1, 2, 3, 4])
print(arr)

# Q2: Check the Type and Data Type of an Array
# Sample Input: arr = np.array([1, 2, 3, 4])
# Sample Output:
# <class 'numpy.ndarray'>
# int64
q(2)
arr = np.array([1, 2, 3, 4])
print(type(arr))
print(arr.dtype)

# Q3: All Items Share One Type
# Sample Input: arr = np.array([1, 2.5, 3])
# Sample Output:
# [1.  2.5 3. ]
# float64
q(3)
arr = np.array([1, 2.5, 3])
print(arr)
print(arr.dtype)

# Q4: Create a 2D Array and Find Its Shape and Dimensions
# Sample Input: arr2d = [[1, 2, 3], [4, 5, 6]]
# Sample Output:
# (2, 3)
# 2
q(4)
arr2d = np.array([[1, 2, 3], [4, 5, 6]])
print(arr2d.shape)
print(arr2d.ndim)

# Q5: Create a 3D Array
# Sample Input: arr3d = [[[1], [2]], [[3], [4]]]
# Sample Output:
# (2, 2, 1)
# 3
q(5)
arr3d = np.array([[[1], [2]], [[3], [4]]])
print(arr3d.shape)
print(arr3d.ndim)

# Q6: Index a 1D Array
# Sample Input: arr = [10, 20, 30, 40]
# Sample Output:
# 20
# 40
q(6)
arr = np.array([10, 20, 30, 40])
print(arr[1])
print(arr[-1])

# Q7: Slice a 1D Array
# Sample Input: arr = [10, 20, 30, 40]
# Sample Output:
# [20 30]
# [40 30 20 10]
q(7)
arr = np.array([10, 20, 30, 40])
print(arr[1:3])
print(arr[::-1])

# Q8: Index and Slice a 2D Array
# Sample Input: arr2d = [[1, 2, 3], [4, 5, 6]]
# Sample Output:
# 6
# [1 2 3]
# [2 5]
q(8)
arr2d = np.array([[1, 2, 3], [4, 5, 6]])
print(arr2d[1, 2])
print(arr2d[0])
print(arr2d[:, 1])

# Q9: Reshape an Array
# Sample Input: arr = [[1, 2, 3], [4, 5, 6]]
# Sample Output:
# [[1 2]
#  [3 4]
#  [5 6]]
q(9)
arr = np.array([[1, 2, 3], [4, 5, 6]])
reshaped = arr.reshape(3, 2)
print(reshaped)

# Q10: Element-wise Operations
# Sample Input: arr1 = [1, 2, 3], arr2 = [4, 5, 6]
# Sample Output:
# [5 7 9]
# [2 4 6]
q(10)
arr1 = np.array([1, 2, 3])
arr2 = np.array([4, 5, 6])
print(arr1 + arr2)
print(arr1 * 2)

# Q11: Dot Product
# Sample Input: arr1 = [1, 2, 3], arr2 = [4, 5, 6]
# Sample Output: 32
q(11)
arr1 = np.array([1, 2, 3])
arr2 = np.array([4, 5, 6])
print(arr1 @ arr2)

# Q12: Universal Functions
# Sample Input: arr = [1, 2, 3]
# Sample Output:
# [1.         1.41421356 1.73205081]
# [ 2.71828183  7.3890561  20.08553692]
q(12)
arr = np.array([1, 2, 3])
print(np.sqrt(arr))
print(np.exp(arr))

# Q13: Aggregation Functions
# Sample Input: arr = [[1, 2, 3], [4, 5, 6]]
# Sample Output:
# 21
# 3.5
# 1
# [4 5 6]
q(13)
arr = np.array([[1, 2, 3], [4, 5, 6]])
print(np.sum(arr))
print(np.mean(arr))
print(np.min(arr))
print(np.max(arr, axis=0))

# Q14: Row and Column Totals
# Sample Input: arr = [[1, 2, 3], [4, 5, 6]]
# Sample Output:
# [ 6 15]
# [5 7 9]
q(14)
arr = np.array([[1, 2, 3], [4, 5, 6]])
print(np.sum(arr, axis=1))
print(np.sum(arr, axis=0))

# Q15: Broadcasting
# Sample Input: arr = [1, 2, 3], table = [[1, 2, 3], [4, 5, 6]], bonus = [10, 20, 30]
# Sample Output:
# [11 12 13]
# [[11 22 33]
#  [14 25 36]]
q(15)
arr = np.array([1, 2, 3])
print(arr + 10)
table = np.array([[1, 2, 3], [4, 5, 6]])
bonus = np.array([10, 20, 30])
print(table + bonus)

# Q16: Copy vs View
# Sample Input: arr = [1, 2, 3], then arr[0] = 99
# Sample Output:
# [99  2  3]
# [1 2 3]
# [99  2  3]
q(16)
arr = np.array([1, 2, 3])
copy_arr = arr.copy()
view_arr = arr.view()
arr[0] = 99
print(arr)
print(copy_arr)
print(view_arr)

# Q17: Random Numbers
# Sample Input: np.random.rand(3, 2)
# Sample Output:
# (3, 2)
# True
q(17)
rand_arr = np.random.rand(3, 2)
print(rand_arr.shape)
print(np.all(rand_arr >= 0) and np.all(rand_arr < 1))

# Q18: Linear Algebra: Inverse and Determinant
# Sample Input: matrix = [[1, 2], [3, 4]]
# Sample Output:
# [[-2.   1. ]
#  [ 1.5 -0.5]]
# -2.0
q(18)
from numpy.linalg import inv, det

matrix = np.array([[1, 2], [3, 4]])
print(np.round(inv(matrix), 2))
print(round(det(matrix), 2))

# Q19: Save and Load an Array
# Sample Input: arr = [1, 2, 3]
# Sample Output: [1 2 3]
q(19)
arr = np.array([1, 2, 3])
np.save("myarray.npy", arr)
loaded = np.load("myarray.npy")
print(loaded)

# Q20: Convert Celsius to Fahrenheit for a Whole Array
# Sample Input: celsius = [0, 20, 37, 100]
# Sample Output: [ 32.   68.   98.6 212. ]
q(20)
celsius = np.array([0, 20, 37, 100])
fahrenheit = celsius * 9 / 5 + 32
print(fahrenheit)

# Q21: Matrix Multiplication
# Sample Input: a = [[1, 2], [3, 4]], b = [[5, 6], [7, 8]]
# Sample Output:
# [[19 22]
#  [43 50]]
q(21)
a = np.array([[1, 2], [3, 4]])
b = np.array([[5, 6], [7, 8]])
print(a @ b)

# Q22: Average of Each Row and Each Column
# Sample Input: marks = [[1, 2, 3], [4, 5, 6]]
# Sample Output:
# [2. 5.]
# [2.5 3.5 4.5]
q(22)
marks = np.array([[1, 2, 3], [4, 5, 6]])
print(np.mean(marks, axis=1))
print(np.mean(marks, axis=0))
