from collections import defaultdict
import numpy as np
from math import inf

a=np.loadtxt('data3a.txt',delimiter=',',dtype=int)
b=np.loadtxt('data3b.txt',delimiter=',',dtype=int)
c=np.loadtxt('data3c.txt',delimiter=',',dtype=int)

a=a.reshape((-1,2))
b=b.reshape((-1,2))
c=c.reshape((-1,2))

row=col=0
pos=defaultdict(int)
tmp=[]
for x,y in a:
    col+=x+1
    tmp=tmp+[0]*x+[int(y)]
    if col>6:
        row+=1
        col%=6
    pos[row]+=y

tmp+=[0]*(24-len(tmp))
t=np.reshape(tmp,(4,6))
print(t)

mx=-inf
idx=0
for k,v in pos.items():
    if v>mx:
        mx=v
        idx=k
print('data 3a answer=',idx,mx)

col=row=0
pos=defaultdict(int)
for x,y in b:
    col+=x+1
    if col > 150:
        row += 1
        col %= 150
    pos[row] += y

for k,v in pos.items():
    if v>mx:
        mx=v
        idx=k
print('data 3b answer=',idx,mx)


col=row=0
pos=defaultdict(int)
for x,y in c:
    col+=x+1
    if col > 10**6:
        row += 1
        col %= 10**6
    pos[row] += y

for k,v in pos.items():
    if v>mx:
        mx=v
        idx=k
print('data 3c answer=',idx,mx)