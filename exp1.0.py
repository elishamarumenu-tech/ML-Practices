import pandas as pd
data={
    "rollno":[101,102,103,104,105],
    "name":["a","b","c","d","e"],
    "dept":["Cse","Aiml","Aiml","IT","Aiml"],
    "marks":[60,60,34,38,90],
    "status":["pass","pass","fail","pass","Fail"]
}
df=pd.DataFrame(data)
print(df)


print(df.head(3))  # for printing first three records

print(df.tail(3))  # for printing last three records

print(df.shape)  # It will print matrix shape of database

print(df.dtypes) # It will print data types of each column

arr=df.columns.tolist()  # converting dict into list
print(arr)

print(df[['rollno','marks','status']])  # It will print selected columns

# to add new column after creating dataframe
df["DOB"]=pd.to_datetime([" 2000-01-01"," 2001-02-02"," 2002-03-03"," 2003-04-04"," 2004-05-05"])
print(df)

# filter  by row by condition
print(df[df["dept"] == "Aiml"])  # It will print rows where dept is "Aiml"

print(df[df["marks"] > 51])  # It will print rows where marks is greater than 51

# split year from entire date

df["birthyear"]=df["DOB"].dt.year
print(df)

df["birthmonth"]=df["DOB"].dt.month
print(df)

df["birthday"]=df["DOB"].dt.day
print(df)

df["month_name"]=df["DOB"].dt.month_name()
print(df)

df["day_name"]=df["DOB"].dt.day_name()
print(df)


# and => &      or => |     not => ~
print(df[(df["dept"] == "Aiml") & (df["marks"] > 50)])   # It will print rows where dept is "Aiml" and marks is greater than 50

