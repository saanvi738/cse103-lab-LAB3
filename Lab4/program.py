import numpy as np

# Step 1: read input
n = int(input())
numbers = list(map(int, input().split()))

# Step 2: create NumPy array
arr = np.array(numbers)

# Step 3: max, min, mean
print("Maximum:", arr.max())
print("Minimum:", arr.min())
print("Mean:", arr.mean())

# Step 4: elements at indices 1, 3, 5, ... using slicing
print("Elements at odd indices:", arr[1::2])

# Step 5: add 5 to every element (vectorized)
added = arr + 5
print("Array after adding 5:", added)

# Step 6: mean with exactly two decimal places
print(f"Mean (2 decimals): {arr.mean():.2f}")