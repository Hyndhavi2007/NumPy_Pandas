import numpy as np
restaurant_types = np.array(['biryani','chinese','pizza','burger','cafe'])
vectorized_upper = np.vectorize(str.upper)
print("Vectorized upper: ",vectorized_upper(restaurant_types))
sales_data = np.array([
    [1, 150000, 180000, 220000, 250000],
    [2, 120000, 140000, 160000, 190000],
    [3, 200000, 230000, 260000, 300000],
    [4, 180000, 210000, 240000, 270000],
    [5, 160000, 185000, 205000, 230000]
])
monthly_avg = sales_data[:,1:] /12
print(monthly_avg)

