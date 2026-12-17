########### MATPLOTLIB AND PANDAS ############################
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
#read sales 
df=pd.read_csv("sales.csv")
# print(df.head())


#create revenue column
df["Revenue"]=df["Quantity"]*df["Price"]
# print(df)

#bar chart - category wise
cat_rev=df.groupby("Category")["Revenue"].sum()
# print(cat_rev)

# cat_rev.plot(
#   kind="bar",
#   color="skyblue",
#   edgecolor="black"
# )
# plt.title("Category wise revenue")
# plt.xlabel("Category")
# plt.ylabel("Revenue")
# plt.xticks(rotation=30)
# plt.show()

# cat_qty=df.groupby("Category")["Quantity"].sum()
# plt.pie(
#   cat_qty,
#   labels=cat_qty.index,
#   autopct="1.11f%%",
#   startangle=90
# )
# plt.title("category wise quantity")
# plt.show()

# plt.hist(
#   df["Price"],
#   bins=6,
#   color="orange",
#   edgecolor="green"
# )
# plt.title("Distribution of product price")
# plt.xlabel("Product price")
# plt.ylabel("No.of products")
# plt.show()

#scatter plot
# plt.scatter(
#   df["Quantity"],
#   df["Revenue"],
#   color="crimson",
#   s=100
# )
# plt.title("Quantity vs revenue")
# plt.xlabel("Quantity")
# plt.ylabel("Revenue")
# plt.grid(True)
# plt.show()

#line plot
plt.plot(
  df["OrderID"],
  df["Revenue"],
  color="crimson",
  marker="*"
)
plt.title("revenue across orders")
plt.xlabel("OrderID")
plt.ylabel("Revenue")
plt.grid(True)
plt.show()