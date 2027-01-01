import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df =pd.DataFrame({
  "total_bill":[200, 350, 500, 150, 400, 600],
  "tip":[20, 40, np.nan, 15, 50, 60]
})

print(df)
