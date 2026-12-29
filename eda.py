import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "creditcard.csv"
OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

# --- Load Dataset ---
df = pd.read_csv(DATA_PATH)
df.columns = df.columns.str.strip()

print("=" * 60)
print("Credit Card Fraud Detection - Exploratory Data Analysis")
print("=" * 60)
print("\nFirst 5 rows:")
print(df.head())
print("\nDataset Shape:", df.shape)
print("\nColumns:", df.columns.tolist())

print("\nDataset Info:")
df.info()

print("\nMissing Values (Top 10):")
print(df.isnull().sum().sort_values(ascending=False).head(10))

print("\nDuplicate Records:", df.duplicated().sum())

print("\nClass Distribution:")
print(df["Class"].value_counts())
print("\nClass Percentage:")
print(df["Class"].value_counts(normalize=True) * 100)

# 1. Fraud vs. Legitimate Distribution
plt.figure(figsize=(7, 5))
sns.countplot(data=df, x="Class")
plt.title("Fraud vs. Legitimate Transactions")
plt.xlabel("Transaction Class (0 = Legitimate, 1 = Fraud)")
plt.ylabel("Number of Transactions")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "fraud_distribution.png", dpi=300)
plt.close()

# 2. Transaction Amount Distribution
plt.figure(figsize=(9, 5))
sns.histplot(
    data=df, x="Amount", hue="Class", bins=50, log_scale=(False, True), element="step"
)
plt.title("Transaction Amount Distribution")
plt.xlabel("Amount")
plt.ylabel("Count (log scale)")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "transaction_amount.png", dpi=300)
plt.close()

print("\nAverage Transaction Amount by Class:")
print(df.groupby("Class")["Amount"].mean())
print("\nMedian Transaction Amount by Class:")
print(df.groupby("Class")["Amount"].median())

# 3. Transactions Over Time
plt.figure(figsize=(10, 5))
sns.histplot(
    data=df, x="Time", hue="Class", bins=50, element="step", stat="count", common_norm=False
)
plt.title("Transactions Over Time")
plt.xlabel("Seconds Since First Transaction")
plt.ylabel("Transaction Count")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "transactions_time.png", dpi=300)
plt.close()

# 4. Feature Correlation Heatmap
correlation = df.corr(numeric_only=True)
plt.figure(figsize=(16, 12))
sns.heatmap(correlation, cmap="coolwarm", center=0, linewidths=0.1)
plt.title("Feature Correlation Heatmap")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "correlation_heatmap.png", dpi=300)
plt.close()

print("\nTop 10 Features Most Correlated with Fraud:")
print(correlation["Class"].drop("Class").sort_values(key=abs, ascending=False).head(10))

print(f"\nEDA completed successfully! Charts saved in: {OUTPUT_DIR}")
