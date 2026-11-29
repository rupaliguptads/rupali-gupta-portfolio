import numpy as np

data = [10, 20, 30, 40, 50, 60, 70, 80, 90]

q1 = np.percentile(data, 25)
q2 = np.percentile(data, 50)
q3 = np.percentile(data, 75)

iqr = q3 - q1

print("Data:", data)
print("Q1 (25th percentile):", q1)
print("Q2 (Median):", q2)
print("Q3 (75th percentile):", q3)
print("IQR:", iqr)
