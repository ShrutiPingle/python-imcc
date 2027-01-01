import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.DataFrame({
    "name": ["Amit", "Priya", "Rahul", "Sneha", "Rohan"],
    "python": [85, 90, np.nan, 75, 80],
    "dbms": [70, 88, 65, np.nan, 90],
    "dsa": [80, 92, 75, 85, 70]
})

# print(df)

pyarr=df["python"].to_numpy()
dbmsarr=df["dbms"].to_numpy()

# print(pyarr)
# print(dbmsarr)

print(df.isnull().sum())

df["dbms"]=df["dbms"].fillna(df["dbms"].mean())
df["python"]=df["python"].fillna(df["python"].mean())

# print(df)

df["total_marks"]=df["python"]+df["dbms"]+df["dsa"]

df["rank"]=df["total_marks"].rank(ascending=False)

# print(df)

plt.plot(
  df["name"],
  df["python"],
  label="python",
  color="orange",
  marker="*"
)

plt.plot(
  df["name"],
  df["dbms"],
  label="dbms",
  color="red",
  marker="o"
)

plt.plot(
  df["name"],
  df["dsa"],
  label="dsa",
  color="purple",
  marker="s"
)

plt.xlabel("students")
plt.ylabel("marks")
plt.show()