# Case Study 2: Problem Statement Using the car_crashes dataset: 
# 1. Create a NumPy array of total crashes from the dataset.(2M) 
# 2. Create a Series for alcohol-related crashes (alcohol). (5 M) 
# 3. Check for missing values and fill missing entries in not_distracted using the column mean. (5 M) 
# 4. Select all rows where speeding rate is greater than median. (5 M) 
# 5. Plot a scatter plot of alcohol vs speeding. (8 M) 

import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

car_crashes=sns.load_dataset('car_crashes')

# 1 
total_crash_np=car_crashes['total'].to_numpy()
print(total_crash_np)

# 2 
alcohol_crashes=pd.Series(car_crashes['alcohol'])
print(alcohol_crashes)

# 3 
print(car_crashes.isnull().sum())
mean_value=car_crashes['not_distracted'].mean()
car_crashes['not_distracted']=car_crashes['not_distracted'].fillna(mean_value)
print(car_crashes.isnull().sum())

# 4 
median_speeding=car_crashes['speeding'].median()
high_speeding=car_crashes[car_crashes['speeding'] > median_speeding]
print(high_speeding)

# 5
plt.scatter(car_crashes['alcohol'], car_crashes['speeding'])
plt.xlabel('Alcohol')
plt.ylabel('Speeding')
plt.title('Alcohol vs Speeding')
plt.grid(True)
plt.show()