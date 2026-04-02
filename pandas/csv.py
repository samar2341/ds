import pandas as pd 

df = pd.read_csv("data.csv")
print(df.head())

df = pd.read_csv("data.csv", index_col="Name")
print(df.head())

df = pd.read_csv("data.csv", usecols=["Name", "Age"])
print(df.head())

df = pd.read_csv("data.csv")
print(df.head())

df = pd.read_csv("data.csv", index_col="Name", usecols=["Name", "Age"])
print(df.head())