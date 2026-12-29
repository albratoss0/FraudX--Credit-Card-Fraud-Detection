import arff
import pandas as pd
import numpy as np
from pathlib import Path
# input and output paths
BASE_DIR = Path(__file__).resolve().parent
input_file = BASE_DIR / "data" / "creditcard.arff"
output_file = BASE_DIR / "data" / "creditcard.csv"

print("Reading ARFF file...")
# Read the ARFF file
# Load the ARFF file using the arff module 
with open(input_file, 'r') as file:
    dataset = arff.load(file)
#Extract the column names 
column = [attributes[0] for attributes in dataset['attributes']]
#convert data into dataframe
df = pd.DataFrame(dataset['data'], columns=column)
# convert fraud labels into integers 
df['Class'] = df['Class'].astype(int)
# Ensure the output directory exists
output_file.parent.mkdir(parents=True, exist_ok=True)
# Save the DataFrame to a CSV file
df.to_csv(output_file, index=False)
print("\n Conversion successful!")
print ("Dataset shape: ", df.shape)
print ("fraud Cases:", (df['Class'] == 1).sum())
print ("Legitimate Cases:", (df['Class'] == 0).sum())
print ("Saved at:", Path(output_file).resolve())
print ("Maximum Transaction Amount:", df['Amount'].max())
    