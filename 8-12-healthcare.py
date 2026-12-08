#HEALTH CARE ANALYSIS
#row:3 illustartive timmings readingd of heart rate
import numpy as np
heart_rate=np.array([[72,80,85],[76,72,84],[82,85,90]])

#avg of each paitent
print(heart_rate.mean(axis=1))

#highest heartrate for each paitent
print(heart_rate.max(axis=0))

#above 80
print(heart_rate>80)