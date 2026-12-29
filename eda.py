import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# ---Load Dataset---
df = pd.read_csv(r"C:\Users\NITRO\Downloads\AI Project\data\creditcard.csv")
# cleaning accidental spaces in column names
df.head()
df.shape
df.columns
df.info()
df.isnull().sum()