import numpy as np 
import math

a = np.array([1,2,3,4])

print(np.sum(a)) # 10
print(np.mean(a)) # 2.5
print(np.max(a)) # 4
print(np.min(a)) # 1

b = np.array([[1,2,3],[4,5,6]])

print(np.sum(b))
print(np.mean(b))
print(np.max(b))
print(np.min(b))

c = np.array([[[1,2,3],[4,5,6]],[[7,8,9],[10,11,12]]])

print(np.sum(c))
print(np.mean(c))
print(np.max(c))
print(np.min(c))