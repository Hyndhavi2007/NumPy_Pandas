import numpy as np
# Indexing
arr = np.array([1,2,3,4,5,6,7,8,9])
print("Basic Slicing: ", arr[2:7])
print("With Step: ", arr[1:8:2])
print("negative Indexing: ", arr[-3])
# 2D array
arr_2d = np.array([
    [1,2,3],
    [4,5,6],
    [7,8,9]
])
print("Specific element: ", arr_2d[1,2])
print("Entire Row: ", arr_2d[1])          
print("Entire Row: ",arr_2d[:, 1])
# Sorting
unsorted = np.array([3,1,4,1,5,9,2,6])
print("Sorted Array: ", np.sort(unsorted))

arr2d_unsorted = np.array([[3,1],[1,2],[2,3]])
print("Sorted 2D array : ", np.sort(arr2d_unsorted, axis = 1))


# Filtering
numbers = np.arange(1,11)
print("Filtering")
print("Numbers: ",numbers)
even_numbers = numbers[numbers % 2 == 0]
print("Even numbers: ", even_numbers)
odd_numbers = numbers[numbers % 2 != 0]
print("Odd numbers: ", odd_numbers)

# Filter with mask
mask = numbers > 5
print("Numbers greater than 5: ", numbers[mask])

# Fancy indexing Vs np.where()
indices = [0,2,4]
print(numbers[indices])
where_result = np.where(numbers> 5)
print(where_result)
print("Indices of numbers greater than 5: ", numbers[where_result])

condition_array = np.where(numbers > 5, "true ", "false")
print(condition_array)

# Adding and removing data
arr1 =  np.array([1,2,3])
arr2 = np.array([4,5,6])
combined = arr1 + arr2
print("Combbined array: ", combined)
combined = np.concatenate((arr1, arr2))
print("Concatenated Array: ", combined)

# arrray compatibility
a = np.array([1,2,3])
b = np.array([4,5,6,7])
c = np.array([7,8,9])

print("Compatibility shapes: ", a.shape == b.shape)

original = np.array([[1,2],[3,4]])
new_row = np.array([[5,6]])
with_new_row = np.vstack((original, new_row))
print("Original: ", original)
print("With new row: ", with_new_row)

new_column = np.array([[7],[8]])
with_new_col = np.hstack((original,new_column))
print("Original: ", original)
print("With new column: ", with_new_col)

# delete
arr3 = np.array([1,2,3,4,5])
deleted = np.delete(arr3, 2)
print("Array after Deletion: ", deleted)