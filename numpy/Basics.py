import numpy as np #aliases (best practice)
#from numpy import * as np

a = np.array([1, 2, 3, 4]) #1d array actually 
print(a)

b = np.array([[1, 2], [3, 4]]) 
#2d array actually
#in a form of
#1 2
#3 4
print(b)

c = np.array([[1,2,3],[4,5,6]])

print(c.shape)   # (2,3)
print(c.ndim)    # 2 (dimension)
print(c.size)    # 6 elements
print(c.dtype)   # data type