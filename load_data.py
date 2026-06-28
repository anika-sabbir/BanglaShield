import pandas as pd


df = pd.read_csv("data/bangla_hate.csv")


print(df.head())


print("Total rows:", df.shape[0])
print("Total columns:", df.shape[1])

print("Columns:", df.columns.tolist())

print(df.iloc[:, -1].value_counts())