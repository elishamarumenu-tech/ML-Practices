import pandas as pd
import numpy as np

df = pd.read_csv("exp2.csv")

print(df.isnull())
print(df.isnull().sum())

df["dept"] = df["dept"].fillna(df["dept"].mode()[0])

df["salary"] = df["salary"].fillna(df["salary"].mean())

df.loc[df["age"] > 100,"age"] = np.nan

df["age"] = df["age"].fillna(df["age"].mean())

df["gender"] = df["gender"].fillna(df["gender"].mode()[0])

df.dropna(inplace=True)

print(df)