import numpy as np

a = np.arange(6) #[0 1 2 3 4 5]
b = a.reshape(2,3) #2 rows and 3 columns

print(b) #[[0 1 2] [3 4 5]]

a = np.arange(6) #[0 1 2 3 4 5]
b = a.reshape(3,2) #3 rows and 2 columns

print(b)

a = np.arange(6)
b = a.reshape(3,-1) #3 rows -1 columns

print(b)

a = np.arange(6)
b = a.reshape(3,-2) #3 rows -2 columns

print(b)