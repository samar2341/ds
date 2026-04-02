import pandas as pd 
data = {
    "name": ["Sam", "Alex", "John"],
    "marks": [85, 90, 78] #list
} #dictionary

df = pd.DataFrame(data) #dataframe
print(df) #prints dataframe

#    name  marks
# 0  Sam     85
# 1  Alex    90
# 2  John    78

df = pd.DataFrame(data, index=["rank1", "rank2", "rank3"]) #index
print(df)

df = pd.DataFrame(data, columns=["name", "marks"]) #columns
print(df)

df = pd.DataFrame(data, index=["rank1", "rank2", "rank3"], columns=["name", "marks"]) #index and columns
print(df)



