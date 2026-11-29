# Variance Calculation

import statistics

marks = [60, 70, 80, 90, 100]

# Calculate Population Variance
population_variance = statistics.pvariance(marks)

# Calculate Sample Variance
sample_variance = statistics.variance(marks)

print("Student Marks:", marks)
print("Population Variance:", population_variance)
print("Sample Variance:", sample_variance)
