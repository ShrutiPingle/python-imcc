import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

tips=sns.load_dataset('tips')
# print(tips[:10])

#1. Extract total bill and tip as NumPy arrays.(2 M)
total_bill_np=tips['total_bill'].to_numpy()
tip_np=tips['tip'].to_numpy()

# print("numpy array- total bill\n",total_bill_np[:10])
# print("numpy array- tips\n",tip_np[:10])

#2. Detect missing values in tip and total bill. (5 M)
missing_total_bill =tips['total_bill'].isna().sum()
missing_tip=tips['tip'].isna().sum()

# print("\nMissing total_bill values:",missing_total_bill) 
# print("Missing tip values:", missing_tip)

#3.
median_tip=tips['tip'].median()
tips['tip']=tips['tip'].fillna(median_tip)

# print("\n median tip:", median_tip)
# print("missing tip values after filling:", tips['tip'].isna().sum())

#4.
tips['tip_percent']=(tips['tip']/tips['total_bill'])*100
tips['tip_rank']=tips['tip_percent'].rank(ascending=False)

# print("\nTop 5 ranked customers:")
# print(tips[['total_bill','tip','tip_percent','tip_rank']].head())

#5. scatter plot
plt.figure(figsize=(8,6))
plt.scatter(tips['total_bill'],tips['tip'])
plt.title("Scatter plot:total bill vs tip")
plt.xlabel("Total bill ₹")
plt.ylabel("tip ₹")
plt.grid(True)
plt.show()