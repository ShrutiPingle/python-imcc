import pandas as pd
import numpy as np

data = {
    "Name": ["Amit", "Priya", "Rahul", "Sneha", "Rohan"],
    "Age": [25, 28, 24, 30, 27],
    "Salary": [30000, 45000, np.nan, 55000, 35000],
    "Department": ["IT", "HR", "IT", "Finance", "HR"],
    "City": ["Pune", "Mumbai", "Pune", None, "Delhi"]
}

df = pd.DataFrame(data)

# print(df)
marks = pd.Series(
    [70, 85, 90],
    index=["Amit", "Priya", "Rahul"]
)

print(df.shape)
print(df.dtypes)