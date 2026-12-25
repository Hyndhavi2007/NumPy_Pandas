import numpy as np
arr = np.array([1,2,3,4,5])
a = arr.copy()
print("Array: ",arr)
a[0] =100
print("Copy array: ",a)
b = arr.view()
b[1] = 200
print("view array: ",b)

