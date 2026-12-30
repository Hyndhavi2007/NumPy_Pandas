import numpy as np
vector1 = np.array([1,2,3,4,5])
vector2 = np.array([6,7,8,9,10])
print("\nvector addition: ",vector1+vector2)
print("\nvector multiplication: ",vector1 *vector2)
print("\nDot product: ",np.dot(vector1,vector2))
angle = np.arccos(np.dot(vector1,vector2)/(np.linalg.norm(vector1)*np.linalg.norm(vector2)))
print("\n Angle: ",angle)