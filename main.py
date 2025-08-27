# 📊 Analyzing Data with Pandas and Visualizing Results with Matplotlib

# =============================
# Importing Required Libraries
# =============================
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# (Optional) Load iris dataset from sklearn if you don't have a CSV
from sklearn.datasets import load_iris

# =============================
# Task 1: Load and Explore the Dataset
# =============================

try:
    # Option 1: Load from CSV (uncomment and provide file path if you have your dataset)
    # df = pd.read_csv("your_dataset.csv")
    
    # Option 2: Load Iris dataset (as example)
    iris = load_iris(as_frame=True)
    df = iris.frame  # Creates a pandas DataFrame
    
    print("✅ Dataset loaded successfully!\n")
except FileNotFoundError:
    print("❌ Error: File not found. Please check the file path.")

# Display first 5 rows
print("First 5 rows of the dataset:")
display(df.head())

# Dataset info
print("\nDataset Info:")
print(df.info())

# Check missing values
print("\nMissing values in dataset:")
print(df.isnull().sum())

# Clean dataset (Iris dataset has no missing values, but here’s how to handle if they exist)
df = df.dropna()

# =============================
# Task 2: Basic Data Analysis
# =============================

# Descriptive statistics
print("\nDescriptive statistics:")
display(df.describe())

# Group by categorical column (target/species)
grouped = df.groupby("target").mean()
print("\nMean values grouped by target (species):")
display(grouped)

# Interesting findings (example observation)
print("\n🔎 Observation: Iris-virginica generally has the largest petal dimensions compared to other species.")

# =============================
# Task 3: Data Visualization
# =============================

# Set style for plots
sns.set(style="whitegrid")

# 1. Line chart (using sepal length as if it were over time just for demo)
plt.figure(figsize=(8,5))
plt.plot(df.index, df["sepal length (cm)"], label="Sepal Length")
plt.title("Line Chart: Sepal Length over Samples")
plt.xlabel("Sample Index")
plt.ylabel("Sepal Length (cm)")
plt.legend()
plt.show()

# 2. Bar chart (average petal length per species)
plt.figure(figsize=(8,5))
sns.barplot(x="target", y="petal length (cm)", data=df, ci=None)
plt.title("Bar Chart: Average Petal Length by Species")
plt.xlabel("Species (0=setosa, 1=versicolor, 2=virginica)")
plt.ylabel("Average Petal Length (cm)")
plt.show()

# 3. Histogram (distribution of sepal width)
plt.figure(figsize=(8,5))
plt.hist(df["sepal width (cm)"], bins=15, color="skyblue", edgecolor="black")
plt.title("Histogram: Distribution of Sepal Width")
plt.xlabel("Sepal Width (cm)")
plt.ylabel("Frequency")
plt.show()

# 4. Scatter plot (sepal length vs petal length)
plt.figure(figsize=(8,5))
sns.scatterplot(x="sepal length (cm)", y="petal length (cm)", hue="target", data=df, palette="viridis")
plt.title("Scatter Plot: Sepal Length vs Petal Length")
plt.xlabel("Sepal Length (cm)")
plt.ylabel("Petal Length (cm)")
plt.legend(title="Species")
plt.show()

# =============================
# Final Notes / Observations
# =============================
print("""
📌 Key Findings:
1. The Iris dataset has no missing values.
2. Iris-virginica tends to have larger petals compared to other species.
3. Sepal width distribution shows most values fall between 2.5–3.5 cm.
4. Scatter plot clearly separates species based on petal and sepal dimensions.
""")
