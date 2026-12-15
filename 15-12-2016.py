import pandas as pd

df=pd.read_csv("sales.csv")#reading csv file
# print(df)
# print(df.head())#returns first five records
# print(df.tail())#returns last five records
# print(df.shape)#returns number of rows and columns
# print(df.info())#returns column datatypes and not-null values ,basically information

# print(df.describe())# returns statstical summary such as count.mean,min,max,std diviation etc
# print(df["Category"].unique())#returns unique values
# print(df["Category"].value_counts())#returns the count of occurance of unique category

# # the products based on the price
# exp_product= df[df['Price']>100]
# print("EXPENSIVE PRODUCTS:\n",exp_product)

# #filteringthe data based on multiple conditions
# res=df[(df["Category"]=="Electronics")& (df["Price"]>100)]
# print("Expensive products in Electronics:\n",res)

#Handling Missing values and duplicate dat
data={
  "Name":["rohan","harshita","chitra","rohan","ameya","chitra"],
  "Marks":[85,75,None,85,None,74],
  "Attendence":[72,56,None,85,72,None]
}
df=pd.DataFrame(data)
# print(df)

#identify missing values
# print(df.isnull())

#count missing values column wise
# print(df.isnull().sum())

#remove records containing the missing values
clean_df=df.dropna()
# print(clean_df)

df["Marks"]=df["Marks"].fillna(df["Marks"].mean())
df["Attendence"]=df["Attendence"].fillna(df["Attendence"].mean())
# print(df)

#identify duplicate records
# print(df.duplicated())

#remove duplicate records
df=df.drop_duplicates()
print(df)