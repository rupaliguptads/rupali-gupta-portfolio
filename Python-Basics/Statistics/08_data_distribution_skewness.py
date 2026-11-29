# Data Distribution and Skewness

import statistics

# Three types of data distributions
symmetric_data = [10, 20, 30, 40, 50]
positive_skewed_data = [10, 12, 15, 18, 20, 22, 100]
negative_skewed_data = [1, 78, 82, 85, 88, 90, 92]

# Function to display data distribution
def analyze_data(name, data):
    mean_value = statistics.mean(data)
    median_value = statistics.median(data)

    print("\n" + name)
    print("Data:", data)
    print("Mean:", round(mean_value, 2))
    print("Median:", round(median_value, 2))

    if mean_value > median_value:
        print("Distribution: Positively Skewed")
    elif mean_value < median_value:
        print("Distribution: Negatively Skewed")
    else:
        print("Distribution: Approximately Symmetric")

# Analyze all three datasets
analyze_data("Symmetric Data", symmetric_data)
analyze_data("Positive Skewness Data", positive_skewed_data)
analyze_data("Negative Skewness Data", negative_skewed_data)
