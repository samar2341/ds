import pandas as pd

s = pd.Series([10, 20, 30])
print(s) #prints in series format

s = pd.Series([10, 20, 30], index=['a', 'b', 'c'])
print(s)

s = pd.Series({'a': 10, 'b': 20, 'c': 30})
print(s)

s = pd.Series({'a': 10, 'b': 20, 'c': 30}, index=['b', 'c', 'd'])
print(s)