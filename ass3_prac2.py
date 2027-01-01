import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

df = pd.DataFrame({
    "state": ["MH", "KA", "GJ", "DL", "TN"],
    "total": [15.2, 12.5, np.nan, 18.6, 10.4],
    "alcohol": [4.5, 3.2, 5.1, np.nan, 2.8]
})
# print(df)

tcrash=df["total"].to_numpy()
# print(tcrash)

alchseries=pd.Series(df["alcohol"])
# print(alchseries)

print(df.isnull().sum())

df["total"]=df["total"].fillna(df["total"].mean())
df["alcohol"]=df["alcohol"].fillna(df["alcohol"].mean())

# print(df)

df["rank"]=df["total"].rank(ascending=False)

# print(df)

plt.bar(df["state"],df["total"])
plt.xlabel("state")
plt.ylabel("total crashes")
plt.title("nvm")
plt.show()