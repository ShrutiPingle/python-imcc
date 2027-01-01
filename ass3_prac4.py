import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

df = pd.DataFrame({
    "product": ["Laptop", "Mobile", "Mouse", "Keyboard", "Monitor"],
    "price": [50000, 20000, np.nan, 1500, 12000],
    "quantity": [5, 10, 30, np.nan, 8]
})

price=df["price"].to_numpy()
qty=df["quantity"].to_numpy()

# print(price)
# print(qty)

# print(df.isnull().sum())

df["price"]=df["price"].fillna(df["price"].median())
df["quantity"]=df["quantity"].fillna(df["quantity"].mean())

# print(df)

