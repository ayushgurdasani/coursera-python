# ==========================================================
# DIABETES DATA ANALYSIS - SUMMARY PROGRAM
# ==========================================================
#
# Objective:
# Analyze diabetic vs non-diabetic patients
# and visualize the distribution using a pie chart.
#
# Dataset Column Used:
# Outcome
#
# Outcome:
# 0 = Not Diabetic
# 1 = Diabetic
#
# ==========================================================

# Import Libraries
import pandas as pd
import matplotlib.pyplot as plt

# ----------------------------------------------------------
# STEP 1 : Load Dataset
# ----------------------------------------------------------
#
# Replace 'diabetes.csv' with your actual file name
#
# Example dataset:
# Pregnancies,Glucose,BloodPressure,SkinThickness,
# Insulin,BMI,DiabetesPedigreeFunction,Age,Outcome
#
# ----------------------------------------------------------

df = pd.read_csv("diabetes.csv")

# ----------------------------------------------------------
# STEP 2 : Basic Information
# ----------------------------------------------------------

print("First 5 Rows:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns)

# ----------------------------------------------------------
# STEP 3 : Count Diabetic vs Non-Diabetic Patients
# ----------------------------------------------------------

outcome_counts = df["Outcome"].value_counts()

print("\nOutcome Counts:")
print(outcome_counts)

# ----------------------------------------------------------
# Outcome Meaning
#
# 0 -> Not Diabetic
# 1 -> Diabetic
# ----------------------------------------------------------

not_diabetic = outcome_counts[0]
diabetic = outcome_counts[1]

print("\nNot Diabetic Patients:", not_diabetic)
print("Diabetic Patients:", diabetic)

# ----------------------------------------------------------
# STEP 4 : Calculate Percentages
# ----------------------------------------------------------

total = len(df)

not_diabetic_percent = (not_diabetic / total) * 100
diabetic_percent = (diabetic / total) * 100

print("\nPercentage Analysis:")
print(f"Not Diabetic : {not_diabetic_percent:.2f}%")
print(f"Diabetic     : {diabetic_percent:.2f}%")

# ----------------------------------------------------------
# STEP 5 : Pie Chart Visualization
# ----------------------------------------------------------

labels = ["Not Diabetic", "Diabetic"]

plt.figure(figsize=(6,6))

plt.pie(
    df["Outcome"].value_counts(),
    labels=labels,
    autopct="%0.02f%%"
)

plt.title("Diabetes Distribution")

plt.legend()

plt.show()

# ----------------------------------------------------------
# FINAL CONCLUSION
# ----------------------------------------------------------

print("\nConclusion:")

if not_diabetic > diabetic:
    print(
        f"{not_diabetic_percent:.2f}% people are Not Diabetic "
        f"and {diabetic_percent:.2f}% are Diabetic."
    )
else:
    print(
        f"{diabetic_percent:.2f}% people are Diabetic "
        f"and {not_diabetic_percent:.2f}% are Not Diabetic."
    )

print("\nAnalysis Completed Successfully!")