import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
data = pd.read_csv("age_data.csv")

# Clean data
data = data.dropna(subset=["Age"])
data["Age"] = data["Age"].astype(int)

# Create age groups
def age_group(age):
    if age <= 12:
        return "Child"
    elif age <= 19:
        return "Teen"
    elif age <= 35:
        return "Young Adult"
    elif age <= 55:
        return "Adult"
    else:
        return "Senior"

data["Age Group"] = data["Age"].apply(age_group)

# Show data
print("\nFirst 5 rows:")
print(data.head())

print("\nAge group counts:")
print(data["Age Group"].value_counts())

# Plot age distribution
plt.figure()
plt.hist(data["Age"], bins=10)
plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Count")
plt.show()

# Plot age group count
plt.figure()
data["Age Group"].value_counts().plot(kind="bar")
plt.title("Age Group Analysis")
plt.xlabel("Age Group")
plt.ylabel("Count")
plt.show()
# -----------------------------
# Gender-wise Age Group Analysis
# -----------------------------

gender_age_group = data.groupby(["Age Group", "Gender"]).size().unstack()

print("\nGender-wise Age Group Distribution:")
print(gender_age_group)

# Plot gender-wise age group bar chart
gender_age_group.plot(kind="bar")
plt.title("Gender-wise Age Group Analysis")
plt.xlabel("Age Group")
plt.ylabel("Count")
plt.show()

# -----------------------------
# Age Group Pie Chart
# -----------------------------

age_group_counts = data["Age Group"].value_counts()

plt.figure()
plt.pie(age_group_counts, labels=age_group_counts.index, autopct='%1.1f%%')
plt.title("Age Group Distribution")
plt.show()

# -----------------------------
# Gender Distribution Pie Chart
# -----------------------------

gender_counts = data["Gender"].value_counts()

plt.figure()
plt.pie(gender_counts, labels=gender_counts.index, autopct='%1.1f%%')
plt.title("Gender Distribution")
plt.show()

# -----------------------------
# Box Plot: Age by Gender
# -----------------------------

plt.figure()
data.boxplot(column="Age", by="Gender")
plt.title("Age Distribution by Gender")
plt.suptitle("")
plt.xlabel("Gender")
plt.ylabel("Age")
plt.show()

# -----------------------------
# Average Height per Age Group
# -----------------------------

avg_height = data.groupby("Age Group")["Height_cm"].mean()

plt.figure()
avg_height.plot(kind="bar")
plt.title("Average Height per Age Group")
plt.xlabel("Age Group")
plt.ylabel("Height (cm)")
plt.show()

# -----------------------------
# Scatter Plot: Age vs Height
# -----------------------------

plt.figure()
plt.scatter(data["Age"], data["Height_cm"])
plt.title("Age vs Height")
plt.xlabel("Age")
plt.ylabel("Height (cm)")
plt.show()

