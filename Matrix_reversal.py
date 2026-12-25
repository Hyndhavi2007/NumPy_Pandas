import numpy as np
arr = np.arange(1,17).reshape(4,4)
print("Array: ",arr)
print("Reverse all rows: ",arr[::-1,:])
print("reverse all columns: ", arr[:,::-1])
print("reverse both arrays and columns: ",arr[::-1,::-1])