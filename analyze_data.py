import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# ==========================================
# LOAD DATASET
# ==========================================

file_path = "Dataset for Data Analytics.xlsx"

df = pd.read_excel(file_path)

print("===== DATASET HEAD =====")
print(df.head())

# ==========================================
# BASIC INFORMATION
# ==========================================

print("\n===== DATASET INFO =====")
print(df.info())

print("\n===== DATASET SHAPE =====")
print(df.shape)

# ==========================================
# BASIC STATISTICS
# ==========================================

print("\n===== BASIC STATISTICS =====")
print(df.describe())

# Mean
print("\n===== MEAN =====")
print(df.mean(numeric_only=True))

# Median
print("\n===== MEDIAN =====")
print(df.median(numeric_only=True))

# Count
print("\n===== COUNT =====")
print(df.count())

# ==========================================
# CHECK MISSING VALUES
# ==========================================

print("\n===== MISSING VALUES =====")
print(df.isnull().sum())

# ==========================================
# IDENTIFY OUTLIERS
# ==========================================

print("\n===== OUTLIER DETECTION =====")

numeric_columns = df.select_dtypes(include=np.number).columns

for col in numeric_columns:
    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)
    IQR = Q3 - Q1

    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR

    outliers = df[
        (df[col] < lower_bound) |
        (df[col] > upper_bound)
    ]

    print(f"\nColumn: {col}")
    print(f"Number of Outliers: {len(outliers)}")

# ==========================================
# TREND ANALYSIS
# ==========================================

print("\n===== TREND ANALYSIS =====")

for col in numeric_columns:
    print(f"\nTrend for {col}")
    print(df[col].value_counts().head())

# ==========================================
# DATA VISUALIZATION
# ==========================================

# Histogram plots
for col in numeric_columns:
    plt.figure(figsize=(6,4))
    sns.histplot(df[col], kde=True)
    plt.title(f"Distribution of {col}")
    plt.savefig(f"{col}_distribution.png")
    plt.close()

# Boxplots for outlier detection
for col in numeric_columns:
    plt.figure(figsize=(6,4))
    sns.boxplot(x=df[col])
    plt.title(f"Boxplot of {col}")
    plt.savefig(f"{col}_boxplot.png")
    plt.close()

# ==========================================
# KEY OBSERVATIONS
# ==========================================

print("\n===== KEY OBSERVATIONS =====")

print("""
1. Dataset analyzed successfully.
2. Basic statistics calculated.
3. Missing values identified.
4. Outliers detected using IQR method.
5. Distribution plots generated.
6. Trends identified from numeric columns.
""")

# ==========================================
# SAVE OUTPUT
# ==========================================

with open("analysis_output.txt", "w") as file:
    file.write("DATA ANALYSIS COMPLETED SUCCESSFULLY")

print("\nAnalysis completed successfully!")