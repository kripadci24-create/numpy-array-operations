# Basic Array Operations using NumPy
# Task: Creation, reshaping, slicing, broadcasting, and multiplication

import numpy as np
import time

print("=== BASIC ARRAY OPERATIONS USING NUMPY ===\n")

# -------------------------------------------------
# Test Case 1
# Create 3x3 array, reshape to 1x9, display values
# -------------------------------------------------

print("Test Case 1:")

array_3x3 = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

print("Original 3x3 Array:")
print(array_3x3)

reshaped_array = array_3x3.reshape(1, 9)

print("Reshaped 1x9 Array:")
print(reshaped_array)

# -------------------------------------------------
# Test Case 2
# Element-wise multiplication of 2D arrays
# -------------------------------------------------

print("\nTest Case 2:")

A = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

B = np.array([
    [2, 2, 2],
    [3, 3, 3]
])

result = A * B # element-wise multiplication

print("Array A:")
print(A)

print("Array B:")
print(B)

print("Element-wise Multiplication Result:")
print(result)

# -------------------------------------------------
# Indexing and Slicing Example
# -------------------------------------------------

print("\nIndexing and Slicing Example:")

print("Element at row 2, col 3:", array_3x3[1, 2])
print("First row:", array_3x3[0])
print("First column:", array_3x3[:, 0])

# -------------------------------------------------
# Broadcasting Example
# -------------------------------------------------

print("\nBroadcasting Example:")

broadcast_result = array_3x3 + 10
print("Array after adding 10 (broadcasting):")
print(broadcast_result)

# -------------------------------------------------
# Difference: Python List vs NumPy Array
# -------------------------------------------------

print("\nPerformance Comparison: Python List vs NumPy Array")

size = 1000000

python_list = list(range(size))
numpy_array = np.arange(size)

start = time.time()
python_result = [x * 2 for x in python_list]
end = time.time()
print("Python list time:", end - start, "seconds")

start = time.time()
numpy_result = numpy_array * 2
end = time.time()
print("NumPy array time:", end - start, "seconds")

print("\nObservation: NumPy arrays are faster and more memory-efficient than Python lists.")