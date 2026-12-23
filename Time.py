import time
import numpy as np
start = time.time()
py_list = [i*2 for i in range(10000)]
print("\nList in operation: ", time.time() - start)
start = time.time()
np_array = np.arange(10000) * 2
print("\nNumPy in operation: ", time.time()- start)
