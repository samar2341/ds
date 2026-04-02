import numpy as np

a = np.array([10,20,30,40])

print(a[1])     # 20
print(a[1:3])   # [20 30]

print(a[:2])    # [10 20]
print(a[1:])    # [20 30 40]

print(a[::2])   # [10 30]
print(a[::-1])  # [40 30 20 10]

b = np.array([[1,2,3],[4,5,6]])

print(b[0,1])   # 2
print(b[:,1])   # column 1
print(b[1,:])   # row 1

c = np.array([[[1,2,3],[4,5,6]],[[7,8,9],[10,11,12]]])

print(c[0,1,2])
print(c[:,1,:])
print(c[1,:,:])

print(c.shape)
print(c.ndim)
print(c.size)
print(c.dtype)
