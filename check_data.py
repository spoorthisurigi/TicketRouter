
import pandas as pd

file1 = "data/raw/synthetic_tickets_1.csv"
file2 = "data/raw/synthetic_tickets_2.csv"

df1 = pd.read_csv(file1)
df2 = pd.read_csv(file2)

print("Dataset 1 shape:", df1.shape)
print("Dataset 2 shape:", df2.shape)

print("Both datasets loaded successfully!")
