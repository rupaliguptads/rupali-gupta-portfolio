# Outlier Detection using IQR

import numpy as np

data = [10, 12, 15, 18, 20, 22, 25, 28, 100]

# Calculate Q1 and Q3
q1 = np.percentile(data, 25)
q3 = np.percentile(data, 75)

# Calculate IQR
iqr = q3 - q1

# Calculate lower and upper bounds
lower_bound = q1 - 1.5 * iqr
upper_bound = q3 + 1.5 * iqr

# Detect outliers
outliers = []

for value in data:
    if value < lower_bound or value > upper_bound:
        outliers.append(value)

# Display results
print("Data:", data)
print("Q1:", q1)
print("Q3:", q3)
print("IQR:", iqr)
print("Lower Bound:", lower_bound)
print("Upper Bound:", upper_bound)
print("Outliers:", outliers)
