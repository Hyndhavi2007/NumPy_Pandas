import numpy as np
arr = np.arange(12)
print("original array: ", arr)
# reshape
reshaped = arr.reshape((3,4))
print("reshaped array: ", reshaped)
flattened = reshaped.flatten()
print("flattened array: ", flattened)
raveled = reshaped.ravel()
print("raveled array: ", raveled)#returns view instead of copy
#transpose
transpose = reshaped.T
print("transposed array: ", transpose)