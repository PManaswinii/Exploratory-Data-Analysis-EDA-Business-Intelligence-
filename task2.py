import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
data = pd.read_csv("students.csv")

# ---------------- EDA ----------------

print("First 5 rows of data:")
print(data.head())

print("\nDataset Information:")
print(data.info())

print("\nStatistical Summary:")
print(data.describe())

# ---------------- BI Visualizations ----------------

# 1 Bar Chart
plt.bar(data["Name"], data["Marks"])
plt.title("Student Marks Comparison")
plt.xlabel("Student Name")
plt.ylabel("Marks")
plt.show()

# 2 Pie Chart
plt.pie(data["Marks"], labels=data["Name"], autopct='%1.1f%%')
plt.title("Marks Distribution")
plt.show()

# 3 Histogram
plt.hist(data["Marks"], bins=5)
plt.title("Marks Distribution Histogram")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()

# 4 Box Plot
plt.boxplot(data["Marks"])
plt.title("Marks Spread Analysis")
plt.ylabel("Marks")
plt.show()

# 5 Scatter Plot
plt.scatter(data["Age"], data["Marks"])
plt.title("Age vs Marks Relationship")
plt.xlabel("Age")
plt.ylabel("Marks")
plt.show()

# ---------------- Business Insights ----------------

print("\nBusiness Insights:")
print("Average Marks:", data["Marks"].mean())
print("Highest Marks:", data["Marks"].max())
print("Lowest Marks:", data["Marks"].min())