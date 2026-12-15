import pandas as pd
df=pd.read_csv("sales.csv")
# print(df)

df["Revenue"]=df["Quantity"]*df["Price"]
# print(df)

# create category
df["Price_category"]=df["Price"].apply(lambda x:"Premium" if x>100 else "Meadium" if x>=30 else "Budget")
# print(df)

