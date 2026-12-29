import numpy as np
# 1 D array
arr_1d = np.array([1,2,3,4,5,6])
print("1D array: ", arr_1d)
# 2D array
arr_2d= np.array([
    [1,2,3,4],
    [7,8,9,10]
])
print("2D array: ", arr_2d)
print(arr_2d.shape)
# list vs numpy array
py_list = [1,2,3]
print(py_list)
print("Python list multiplication",py_list * 2)
# List prints the array i.e duplicates
np_array = np.array([1,2,3])
print("Python numpy multiplication",np_array * 2)
#using an numpy array we get the element wise multiplication
# 2d list
np_array2 = np.array([
    [1,2,3],
    [4,5,6]
])
print("Python numpy multiplication: ", np_array2 * 2)
