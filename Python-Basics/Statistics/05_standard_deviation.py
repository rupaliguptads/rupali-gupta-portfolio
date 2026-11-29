import statistics

marks = [60, 70, 80, 90, 100]

mean_value = statistics.mean(marks)
std_deviation = statistics.pstdev(marks)

print("Student Marks:", marks)
print("Mean:", mean_value)
print("Population Standard Deviation:", round(std_deviation, 2))
