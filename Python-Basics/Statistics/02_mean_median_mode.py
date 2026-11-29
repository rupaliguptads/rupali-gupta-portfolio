# Mean, Median, and Mode
# Practical Statistics using Python

import statistics

marks = [60, 70, 80, 80, 90, 100]

print("STUDENT MARKS:", marks)

# Mean: Average of all values
mean_value = statistics.mean(marks)
print("Mean:", mean_value)

# Median: Middle value of sorted data
median_value = statistics.median(marks)
print("Median:", median_value)

# Mode: Most frequently occurring value
mode_value = statistics.mode(marks)
print("Mode:", mode_value)
