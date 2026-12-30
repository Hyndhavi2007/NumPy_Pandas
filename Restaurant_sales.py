
import numpy as np
import matplotlib.pyplot as plt

# Restaurant sales data
#  Data Structure: [restaurant_id, 2021, 2022, 2023, 2024]

sales_data = np.array([
    [1, 150000, 180000, 220000, 250000],
    [2, 120000, 140000, 160000, 190000],
    [3, 200000, 230000, 260000, 300000],
    [4, 180000, 210000, 240000, 270000],
    [5, 160000, 185000, 205000, 230000]
])
print("==== Zomato sales analysis ==== ")
print("\n Sales data shape ", sales_data.shape)
print("\n Sample data for for the 1st  three restaurant:  ",sales_data[0:3])
# total sales per year
print("\nTotal sales per year: ",np.sum(sales_data,axis =0))
yearly_total = np.sum(sales_data[:,1:],axis = 0)
print("Yearly Total: ",yearly_total)

# Minimum sales per resaturant
Minimum_sales = np.min(sales_data[:,1:],axis = 1)
print("Minimum Sales per restaurant: ",Minimum_sales)
# minimum sales per year
Minimum_sales = np.min(sales_data[:,1:],axis = 0)
print("Minimum Sales per year: ",Minimum_sales)

# maximum sales per year
Maximum_sales = np.max(sales_data[:,1:],axis = 1)
print("Maximum sales per restaurant: ",Maximum_sales)
Maximum_sales = np.max(sales_data[:,1:],axis = 0)
print("Maximum sales per year: ",Maximum_sales)
# Average sales per restaurant
avg_sales = np.mean(sales_data[:,1:],axis = 1)
print("Average Sales per restaurant: ",avg_sales)
cummulative_sales = np.cumsum(sales_data[:,1:],axis =1)
print("Cummulative sales: ",cummulative_sales)
plt.figure(figsize = (8,6))
plt.plot(np.mean(cummulative_sales,axis = 0))
plt.title("Average Cummulative sales across all restaurant ")
plt.xlabel("Years")
plt.ylabel("Sales")
plt.grid(True)
plt.show()