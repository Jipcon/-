from math import inf

import numpy as np

a=np.loadtxt('data1a.txt',delimiter=',',dtype=int)
a=a.reshape((6,4))
mx=-inf
for i in range(6):
    if sum(a[i])>mx:
        mx=sum(a[i])
print(mx)

b=np.loadtxt('data1b.txt',delimiter=',',dtype=int)
b=b.reshape((100,150))
mx=-inf
for i in range(100):
    if sum(b[i])>mx:
        mx=sum(b[i])
print(mx)