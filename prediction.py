import pandas as pd
from sklearn.linear_model import LogisticRegression

# Load dataset
data = pd.read_csv("data/students_data.csv")

# Features
X = data[[
    "Study_Hours",
    "Attendance",
    "Assignments",
    "Previous_Marks",
    "Internal_Score"
]]

y = data["Final_Result"]

# Train model
model = LogisticRegression()
model.fit(X, y)

# New Student Data
new_student = [[6, 88, 9, 78, 80]]

# Prediction
result = model.predict(new_student)

print("\nPredicted Result:\n") 
print(result[0])