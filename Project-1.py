import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error , mean_squared_error
import numpy as np



x = [1,2,3,4,5,6]
y = [52,57,65,70,75,80]

MAE = mean_squared_error(x,y)
MSE = mean_absolute_error(x,y)
RMSE = np.sqrt(MSE)

print("Mean Absolute Error (MAE):",MAE)
print("Mean Squared Error (MSE):",MSE)
print("Root Mean Squared Error (RMSE):", RMSE)



