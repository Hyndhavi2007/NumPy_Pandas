import numpy as np
arr = np.arange(1,10).reshape(3,3)
print("matrix: ",arr)
print("Transpose the matrix: ",arr.T)
print("Reverse the rows: ",arr[::-1])
print("Extract the first 2 columns: ",arr[:,0:2])
print("Flatten the matrix: ", arr.flatten())
