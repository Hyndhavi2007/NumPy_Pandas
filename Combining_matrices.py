import numpy as np
a = np.arange(1,7).reshape(2,3)
b = np.arange(10,16).reshape(2,3)
print("matrix A: ",a)
print("matrix B: ",b)
print("Combining them verstically: ", np.vstack((a,b)))
print("Combining them horizontally: ", np.hstack((a,b)))