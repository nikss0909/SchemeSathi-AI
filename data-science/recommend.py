import pandas as pd

# Load Dataset
df = pd.read_csv("../dataset/Gov.csv")

# User Input
age = int(input("Enter Age: "))
gender = input("Enter Gender: ")
occupation = input("Enter Occupation: ")
income = int(input("Enter Income: "))
# Recommendation Logic

def calculate_score(row, age , occupation , income):
    score = 0

    if row["Age_Min"]<= age <=row["Age_Max"]:
        score += 30;
    if row["Occupation"] == occupation:
        score += 40

    if income <= row["Income_Limit"]:
        score += 30
    return score

df["Score"] = df.apply(
    lambda row: calculate_score(
        row,
        age,
        occupation,
        income
    ),
    axis=1
)

recommended = df.sort_values(
    by="Score",
    ascending=False
)

print(
    recommended[
        ["Scheme_Name", "Benefits", "Score"]
    ].head(10)
)