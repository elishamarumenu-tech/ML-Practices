import pandas as pd
import numpy as np

# read file
df=pd.read_csv("exp2.0 file.csv")
print(df)

# handling missing values
print(df.isnull())
print(df.isnull().sum())



# # filter based on aiml
# f1=df[df["dept"]=="AIML"]
# print(f1)
# f1.to_csv("aiml_dept.csv",index=False)

# remove the entire row of missing values
# df.dropna(inplace=True)
# print(df)


# df["dept"]=df["dept"].fillna("NA")
# print(df)

# replace with mean,median,mode
df["dept"]=df["dept"].fillna(df["dept"].mode()[0])
print(df)

# finding duplicate values or rows
print(df.duplicated())
# used to count the number of duplicate rows
print(df.duplicated().sum())
# remove duplicated
df.drop_duplicates(inplace=True)
print(df)


print(df[df["age"]>100])

df.loc[df["age"]>100,"age"]=np.nan
print(df)

# create missing valus with mean
df["age"]=df["age"].fillna(df["age"].mean())
print(df)

df.to_csv("clean_data.csv",index=False)