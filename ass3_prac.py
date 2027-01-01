import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df =pd.DataFrame({
  "total_bill":[200, 350, 500, 150, 400, 600],
  "tip":[20, 40, np.nan, 15, 50, 60]
})

# print(df)
bill=df["total_bill"].to_numpy()
tip=df["tip"].to_numpy()

# print(bill)
# print(tip)

# print(df[["total_bill","tip"]].isnull())

# print(df[["total_bill","tip"]].isnull().sum())

df["tip"]=df["tip"].fillna(df["tip"].median())

# print(df)

df["tip_per"]=(df["tip"]/df["total_bill"])*100

df["rank"]=df["tip_per"].rank(ascending=False)

# print(df)

plt.scatter(
  df["total_bill"],
  df["tip"],
  color="green"
)
plt.xlabel("Total bill")
plt.ylabel("Tip")
plt.title("Total Bill vs Tip")
plt.show()