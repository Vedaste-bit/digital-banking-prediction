"""
STEP 1: DATA ANALYSIS (EDA)
Dataset: Dataset7_Banking.xlsx
Target: DigitalBankingUsage (Yes/No)
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

sns.set(style="whitegrid")

# ---------------------------------------------------------
# 1. Load data
# ---------------------------------------------------------
df = pd.read_excel("Dataset7_Banking.xlsx")

print("Shape:", df.shape)
print("\nColumn dtypes:\n", df.dtypes)
print("\nFirst rows:\n", df.head())

# ---------------------------------------------------------
# 2. Basic info & missing values
# ---------------------------------------------------------
print("\nMissing values per column:\n", df.isnull().sum())
print("\nDuplicate rows:", df.duplicated().sum())

# Drop CustomerID (identifier, not predictive)
df = df.drop(columns=["CustomerID"])

# ---------------------------------------------------------
# 3. Summary statistics
# ---------------------------------------------------------
print("\nDescriptive statistics:\n", df.describe())

# ---------------------------------------------------------
# 4. Target variable distribution
# ---------------------------------------------------------
print("\nTarget distribution:\n", df["DigitalBankingUsage"].value_counts())
print(df["DigitalBankingUsage"].value_counts(normalize=True) * 100)

plt.figure(figsize=(5, 4))
sns.countplot(x="DigitalBankingUsage", data=df, palette="Set2")
plt.title("Distribution of Digital Banking Usage")
plt.tight_layout()
plt.savefig("target_distribution.png")
plt.show()

# ---------------------------------------------------------
# 5. Distribution of numerical features
# ---------------------------------------------------------
num_cols = df.select_dtypes(include=[np.number]).columns.tolist()

df[num_cols].hist(bins=30, figsize=(14, 10))
plt.tight_layout()
plt.savefig("numeric_distributions.png")
plt.show()

# ---------------------------------------------------------
# 6. Boxplots to check outliers
# ---------------------------------------------------------
plt.figure(figsize=(14, 8))
for i, col in enumerate(num_cols, 1):
    plt.subplot(2, 3, i)
    sns.boxplot(y=df[col], color="skyblue")
    plt.title(col)
plt.tight_layout()
plt.savefig("boxplots.png")
plt.show()

# ---------------------------------------------------------
# 7. Correlation heatmap
# ---------------------------------------------------------
plt.figure(figsize=(8, 6))
sns.heatmap(df[num_cols].corr(), annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.savefig("correlation_heatmap.png")
plt.show()

# ---------------------------------------------------------
# 8. Feature relationship with target
# ---------------------------------------------------------
plt.figure(figsize=(14, 10))
for i, col in enumerate(num_cols, 1):
    plt.subplot(2, 3, i)
    sns.boxplot(x="DigitalBankingUsage", y=col, data=df, palette="Set2")
    plt.title(f"{col} vs DigitalBankingUsage")
plt.tight_layout()
plt.savefig("feature_vs_target.png")
plt.show()

# ---------------------------------------------------------
# 9. Save cleaned dataset for ML step
# ---------------------------------------------------------
df.to_csv("banking_cleaned.csv", index=False)
print("\nCleaned dataset saved as 'banking_cleaned.csv'")
