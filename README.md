# FraudX — Credit Card Fraud Detection

An AI coursework project for preparing, validating, and exploring the Credit Card Fraud Detection dataset.

## Dataset Overview

The dataset contains **284,807** credit card transactions across **31** columns:

- **Features (`30`)**: `Time`, PCA-transformed anonymized features `V1`–`V28`, and `Amount`
- **Target (`1`)**: `Class` (`0` = Legitimate, `1` = Fraud)
- **Class Imbalance**:
  - **Legitimate (`0`)**: `284,315` transactions (`99.827%`)
  - **Fraud (`1`)**: `492` transactions (`0.173%`)

> **Note:** `data/creditcard.arff` and `data/creditcard.csv` (~144 MB each) are stored using **Git LFS**. Make sure Git LFS is installed before cloning or pulling.

## Project Structure

```text
FraudX--Credit-Card-Fraud-Detection/
├── .gitattributes              # Git LFS tracking rules (*.arff, *.csv)
├── .gitignore                  # Ignores __pycache__/, *.pyc, .ipynb_checkpoints/
├── README.md                   # Project documentation
├── convert_dataset.py          # Converts creditcard.arff to data/creditcard.csv
├── eda.py                      # Exploratory data analysis script
├── data/
│   ├── creditcard.arff         # Raw dataset in ARFF format (Git LFS)
│   ├── creditcard.csv          # Converted CSV dataset (Git LFS)
│   └── verify_dataset.py       # Validates dataset shape, counts, and stats
└── outputs/
    ├── fraud_distribution.png  # Fraud vs. legitimate transaction counts
    ├── transaction_amount.png  # Transaction amount distribution by class
    ├── transactions_time.png   # Transactions over time by class
    └── correlation_heatmap.png # Feature correlation matrix
```

## Getting Started

### 1. Clone the Repository

```bash
git lfs install
git clone https://github.com/albratoss0/FraudX--Credit-Card-Fraud-Detection.git
cd FraudX--Credit-Card-Fraud-Detection
git lfs pull
```

### 2. Install Dependencies

```bash
pip install pandas numpy liac-arff matplotlib seaborn
```

### 3. Update File Paths (if running on another machine)

The scripts currently reference the original local workspace paths (`C:\Users\NITRO\Downloads\AI Project\...`). If you run them from a different directory, update the input file paths in `convert_dataset.py`, `data/verify_dataset.py`, and `eda.py` to relative paths (e.g., `Path("data/creditcard.arff")` and `Path("data/creditcard.csv")`).

## Usage

### Convert ARFF to CSV

Reads the ARFF file, converts `Class` labels to integers, and saves `data/creditcard.csv`:

```bash
python convert_dataset.py
```

### Verify the Dataset

Checks row/column counts (`284807` × `31`), missing values, duplicates, class distribution, and summary statistics for `Time` and `Amount`:

```bash
python data/verify_dataset.py
```

### Run Exploratory Data Analysis

Inspects dataset schema, shape, info, and null values:

```bash
python eda.py
```

## Exploratory Visualizations

Charts generated in `outputs/`:

| Fraud Distribution | Transaction Amount |
| :---: | :---: |
| ![Fraud Distribution](outputs/fraud_distribution.png) | ![Transaction Amount](outputs/transaction_amount.png) |

| Transactions Over Time | Feature Correlation Heatmap |
| :---: | :---: |
| ![Transactions Over Time](outputs/transactions_time.png) | ![Feature Correlation Heatmap](outputs/correlation_heatmap.png) |
