import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("data/students_data.csv")

# Attendance vs Final Score
plt.figure(figsize=(8,5))
plt.scatter(data["Attendance"], data["Internal_Score"])
plt.xlabel("Attendance")
plt.ylabel("Internal Score")
plt.title("Attendance vs Internal Score")
plt.grid(True)
plt.show()

# Study Hours Distribution
plt.figure(figsize=(8,5))
plt.hist(data["Study_Hours"], bins=5)
plt.xlabel("Study Hours")
plt.ylabel("Number of Students")
plt.title("Study Hours Distribution")
plt.show()