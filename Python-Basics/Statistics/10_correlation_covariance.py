# Correlation and Covariance

import statistics

# Example data: Study hours and exam marks
study_hours = [1, 2, 3, 4, 5]
exam_marks = [40, 50, 60, 70, 80]

# Calculate correlation
correlation = statistics.correlation(study_hours, exam_marks)

# Calculate sample covariance
covariance = statistics.covariance(study_hours, exam_marks)

# Display results
print("Study Hours:", study_hours)
print("Exam Marks:", exam_marks)

print("\nCorrelation:", round(correlation, 2))
print("Covariance:", round(covariance, 2))

# Interpret correlation
if correlation > 0:
    print("Relationship: Positive Correlation")
elif correlation < 0:
    print("Relationship: Negative Correlation")
else:
    print("Relationship: No Linear Correlation")
