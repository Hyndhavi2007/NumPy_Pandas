import numpy as np
arr = np.array([10,20,30,40])
copy_arr = arr.copy()
copy_arr[0] =100
print("original array: ",arr)
print("Copied array: ",copy_arr)
view_arr = arr.view()
view_arr[0] =100
print("Copied array: ",copy_arr)
print("View array: ",view_arr)


