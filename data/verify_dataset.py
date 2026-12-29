import pandas as pd
from pathlib import Path
# load dataset
BASE_DIR = Path(__file__).resolve().parent.parent
file_path = BASE_DIR / "data" / "creditcard.csv"
df = pd.read_csv(file_path)

print ("=" *50)
print ("Credit Card Fraud Detection Dataset")
print ("=" *50)

#Dataset shape
print ("Dataset shape: ", df.shape)
#column information 
print ("Column names: ", df.columns.tolist())
#Dublicate records
print ("Duplicate records: ", df.duplicated().sum())
#missing values 
print ("Missing values: ", df.isnull().sum().sum()) 
#fraud percentage
print ("fraud percentage:", df["Class"].value_counts(normalize=True)[1]*100)
#basic statistics
print ("Basic statistics:", df[["Time", "Amount"]].describe())
#final Validation 
print ("Validation Results:")
print ("Correct number of rows:", len(df) == 284807)
print ("Correct number of columns:", len(df.columns) == 31)
print ("Correct number of fraud counts:", (df['Class'] == 1).sum() == 492)
print ("Correct number of legitimate counts:", (df['Class'] == 0).sum() == 284315)
print ("Dataset validation completed successfully!")
