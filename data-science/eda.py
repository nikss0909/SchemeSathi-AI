import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("../dataset/Gov.csv")

print("Dataset Loaded Successfully")
print(df.shape)

df["Category"].value_counts().plot(kind="bar")

plt.title("Government Schemes by Category")
plt.xlabel("Category")
plt.ylabel("Number of Schemes")

plt.show()

df["Occupation"].value_counts().plot(kind="bar")
plt.title("Schemes by Occupation")
plt.show()

df["Gender"].value_counts().plot(kind="pie", autopct="%1.1f%%")
plt.title("Gender Eligibility")
plt.show()

df["Category"].value_counts().plot(kind="pie", autopct="%1.1f%%")
plt.title("Category Distribution")
plt.show()