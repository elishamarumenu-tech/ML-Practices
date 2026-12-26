import pandas as pd
data={
    "empno":["E101","E102","E103","E104","E105","E106","E107","E108","E109","E110"],
    "empname":["a","b","c","d","e","f","g","h","i","j"],
    "geneder":["M","F","M","F","M","F","M","F","M","F"],
    "dept":["IT","Cse","Aiml","IT","Aiml","Cse","Aiml","IT","Cse","Aiml"],
    "salary":[60000,70000,80000,90000,100000,110000,120000,130000,140000,150000],
    "doj":["2000-01-01","2001-02-02","2000-03-03","2003-04-04","2004-05-05","2005-06-06","2006-07-07","2007-08-08","2008-09-09","2009-10-10"]
}

df=pd.DataFrame(data)
print(df)

# 1)
print(df[(df["dept"]== "IT") & (df["geneder"]== "F") & (df["salary"]> 20000)])

# 2) Employees who joined in the year 2000
df["doj"] = pd.to_datetime(df["doj"])
print(df[df["doj"].dt.year == 2000])
