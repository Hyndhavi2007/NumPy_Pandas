import numpy as np
arr = np.array([10,20,30,40,50,60])
# Indexing
print("Array: ",arr)
print("Index of the elements in the array")
print("First element: ",arr[0])
print("Third Element: ", arr[2])
print("Last element: ", arr[5])
print("Second last element: ", arr[-2])
print("The elements at -1,-3,-5 are ", arr[-1],arr[-3], arr[-5])

arr = np.array([5,10,15,20,25,30,35,40])
print("Array: ", arr)
print("The first 4 elements are ", arr[0:4])
print("The last 4 elements are ",arr[-4:])
print("The elements from index 2 to 5: ", arr[2:6])

print("The  every second element from the array: ", arr[::2])
print("The every third elemet from the arrat: ", arr[: :3])
print("Reverse array: ", arr[::-1])

arr = np.array([
    [1,2,3],
    [4,5,6],
    [7,8,9]
])
print("Array: ", arr)
print("Element 5: ", arr[1,1])
print("Element 9: ", arr[2,2])
print("Element 2: ", arr[0,1])
print("Element 7: ", arr[2,0])

print("The first row from the 2d array: ",arr[0])
print("The second row from the 2d array: ", arr[1])
print("The third roe from the 2d array: ", arr[2])

print("The first column from the 2d array: ",arr[:,0])
print("The second column from the 2d array: ", arr[:,1])
print("the third column from the 2d array: ", arr[:,2])

print("The 2d array: ", arr[:2,:2])

arr = np.arange(1,21)
print("Array: ", arr)
print("reversing the array: ", arr[::-1])

arr = np.arange(1,13)
print("Array: ", arr)
print("The array into 3X4 : ", arr.reshape(3,4))
print("The array into 4X3: ", arr.reshape(4,3))
print("The array into 2X6: ", arr.reshape(2,6))

arr = np.arange(1,25)
print("Array: ",arr)
print("reshaping the array into 2,3,4: ",arr.reshape(2,3,4))

arr = np.array([
    [1,2,3],
    [4,5,6],
    [7,8,9]
])
print("Array: ", arr)
print("3D array to 1D array: ", arr.flatten())
print("using ravel(): ", arr.ravel())
arr = np.array([
    [1,2,3],
    [4,5,6]
])
print("Array 2X3: ",arr)
print("Array in 3X2: ", arr.T)

a = np.array([10, 20, 30])
b = np.array([40, 50, 60])

print("Array a: ",a)
print("Array b: ",b)
print("Concatenating the array a and b: ", np.concatenate((a,b)))

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
print("Array a: ",a)
print("Array b: ",b)
print("Combining them vertically using vstack(): ", np.vstack((a,b)))
print("Combining them horizonatlly using hstack(): ", np.hstack((a,b)))

arr = np.arange(1,13)
print("Array: ", arr)
print("Splitting the array into 4 equal parts: ", np.split(arr,4))