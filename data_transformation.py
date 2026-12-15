import pandas as pd
df=pd.read_csv("sales.csv")
# print(df)

df["Revenue"]=df["Quantity"]*df["Price"]
# print(df)

# create