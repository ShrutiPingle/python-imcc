# SALES ANALYISIS
import numpy as np
#row represents products and column sales
sales=np.array([[100,120,340,160,135],[141,152,153,163,110],[132,156,164,152,105]])
prods=np.array(['laptop','mouse','headphones','mobile','keypad'])

#total sales as per product
tot_sale=sales.sum(axis=0)
print(tot_sale)

#daily avg of all the products
daily_avg=sales.mean(axis=0)
print(daily_avg)

#best selling product
print(prods[np.argmax(tot_sale)])