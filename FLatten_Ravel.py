import numpy as np
arr = np.arange(1,10).reshape(3,3)
print("Array: ",arr)
flatten_arr = arr.flatten()
print("Flatten array: ",flatten_arr)
ravel_arr = arr.ravel()
print("Ravel array: ",ravel_arr)
flatten_arr[0] =100
print(flatten_arr)
ravel_arr[0] =100
print(ravel_arr)
