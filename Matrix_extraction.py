import numpy as np
arr = np.array([
    [10,20,30,40],
    [50,60,70,80],
    [90,100,110,120],
    [130,140,150,160]
])
print("Array: ",arr)
print("The first 2 rows and 2 columns: ", arr[:2,:2])
print("The last 2 rows and 2 columns: ",arr[-2:,:-2])
print("The 2nd column: ",arr[:,1])
print("third row: ",arr[2,:])