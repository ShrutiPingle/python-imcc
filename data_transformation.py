import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_csv("sales.csv")
# print(df)

df["Revenue"]=df["Quantity"]*df["Price"]
# print(df)

# create category
df["Price_category"]=df["Price"].apply(lambda x:"Premium" if x>100 else "Meadium" if x>=30 else "Budget")
# print(df)

df["Discount"]=df["Price"]*0.10
df["Disc_Price"]=df["Price"]-df["Discount"]
# print(df[["Product","Price","Discount","Disc_Price"]])

disc_rates={
  "Electronics":0.10,
  "Furniture":0.15,
  "Office_Supplies":0.15,
  "Stationery":0.08,
}

df["Discount_Rate"]=df["Category"].map(disc_rates)
df["Final_Price"]=(df["Price"]*(1-df["Discount_Rate"]))

# print(df[["Product","Price","Category","Discount_Rate","Final_Price"]])

category_sales=df.groupby("Category")["Revenue"].sum()
# print(category_sales)

category_qt=df.groupby("Category")["Quantity"].sum()
# print(category_qt)

category_report=df.groupby("Category").agg(
  Total_ord=("OrderID","count"),
  Total_qty=("Quantity","sum"),
  Total_rev=("Revenue","sum"),
  Avg_ord_rev=("Revenue","mean"),
  Avg_unit_price=("Price","mean")
)
# print(category_report.round(2))

# overall Summary
# print("Total Revenue:", df["Revenue"].sum())
# print("Total Quantity:", df["Quantity"].sum())
# print("Avergae revenue per order", df["Revenue"].mean())
# print("Highest order revenue", df["Revenue"].max())
# print("Lowest order revenue", df["Revenue"].min())
# print("Total orders:", df["OrderID"].count())



#------------------Combining data frames-----------------
group1=pd.DataFrame({
  "Name":["Swara","Bharat"],
  "Marks":[85,78]
})

group2=pd.DataFrame({
  "Name":["Charu","Dev"],
  "Marks":[65,95]
})

combined=pd.concat(
  [group1,group2],
  ignore_index=True
)
# print(combined)

students=pd.DataFrame({
  "Rno":[101,102,103],
  "Name":["Charu","Dev","Ashish"]
})
marks=pd.DataFrame({
  "Rno":[101,102,103],
  "Python":[78,65,85],
  "DSA":[87,84,96],
  "ADBMS":[85,86,86]
})

res=pd.merge(students,marks,on="Rno")
# print(res)

r1=pd.merge(students,marks,on="Rno",how="inner")
# print(r1)




#--------------------------date time data------------------
sensor_data=pd.DataFrame({
  "Date":[
    "2026-12-01 09:00",
    "2026-12-01 10:00",
    "2026-12-01 11:00",
    "2026-12-02 09:00",
    "2026-12-02 10:00"
  ],
  "Temperature":[25,30,31,29,31],
  "Humidity":[25,30,31,29,31]
})
sensor_data["Date"]=pd.to_datetime(sensor_data["Date"])
# print(sensor_data)

sensor_data["Day"]=sensor_data["Date"].dt.day
sensor_data["Hour"]=sensor_data["Date"].dt.hour
# print(sensor_data)

sensor_data["Dateonly"]=sensor_data["Date"].dt.date
daily_avg=sensor_data.groupby("Dateonly")["Temperature"].mean()
# print(daily_avg)


# --------------visulasiation
df.groupby("Product")["Revenue"].sum().plot(
  kind="bar",
  title="Product wise Revenue"
)
# plt.show()

sensor_data["Temperature"].plot(
  kind="hist",
  title="Temperature distribution",
  bins=5
)
# plt.show()

sensor_data["Temperature"].plot(
  kind="line",
  title="Temperature variation"
)
plt.show()