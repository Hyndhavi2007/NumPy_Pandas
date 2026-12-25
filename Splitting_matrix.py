import numpy as np
arr = np.arange(1,17).reshape(4,4)
print("Matrix 4X4: ",arr)
result_rows = np.vsplit(arr,2) # it splits the matrix horizontally, meaning it divides the array into group of rows.
result_columns =np.hsplit(arr,2)
print("splitting along rows")
print("First split: \n",result_rows[0])
print("Second split: \n",result_rows[1])
print("splitting along columns")
print("First split: \n",result_columns[0])
print("Secong split: \n",result_columns[1])