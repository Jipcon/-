from collections import defaultdict
import numpy as np
from math import inf


a=np.loadtxt('data2a.txt',delimiter=',',dtype=int)
b=np.loadtxt('data2b.txt',delimiter=',',dtype=int)
c=np.loadtxt('data2c.txt',delimiter=',',dtype=int)

a=a.reshape((-1,3))
b=b.reshape((-1,3))
c=c.reshape((-1,3))

col=defaultdict(int)
for x,y,z in a:
    col[x]+=z
mx=-inf
for k,v in col.items():
    mx=max(mx,v)
print(mx)
col=defaultdict(int)
for x,y,z in b:
    col[x]+=z
mx=-inf
for k,v in col.items():
    mx=max(mx,v)
print(mx)

for x,y,z in c:
    col[x]+=z
mx=-inf
for k,v in col.items():
    mx=max(mx,v)
print(mx)