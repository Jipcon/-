from bisect import bisect_left
from collections import defaultdict
import numpy as np
from math import inf

a=np.loadtxt('data4a.txt',delimiter=',',dtype=int)
b=np.loadtxt('data4b.txt',delimiter=',',dtype=int)
c=np.loadtxt('data4c.txt',delimiter=',',dtype=int)
d=np.loadtxt('data4d.txt',delimiter=',',dtype=int)
e=np.loadtxt('data4e.txt',delimiter=',',dtype=int)
f=np.loadtxt('data4f.txt',delimiter=',',dtype=int)

a=a.reshape((-1,2))
b=b.reshape((-1,2))
c=c.reshape((-1,2))
d=d.reshape((-1,2))
e=e.reshape((-1,2))
f=f.reshape((-1,2))

def test(matrix,r,c):
    tmp=[]
    for x,y in matrix:
        tmp+=[0]*int(x)+[int(y)]
    tmp+=[0]*(r*c-len(tmp))
    tmp=np.reshape(tmp,(r,c))
    return tmp
t1=(test(a,2,4))
t2=(test(b,4,3))
print(t1)
print(t2)
t=[[0]*3 for _ in range(2)]
for i,row in enumerate(t1):
    mx,mn=-inf,inf
    for j,col in enumerate(zip(*t2)):
        mx=max(x*y for x,y in zip(row,col))
        mn=min(x*y for x,y in zip(row,col))
        t[i][j]=int(mx+mn)
print(t)


def rec(r,c,matrix):
    row=1
    col=0
    pos=defaultdict(list)
    pos2=defaultdict(list)
    tmp=[]
    for x,y in matrix:
        col+=int(x)+1
        if col>c:
            row+=1
            col%=c
        pos[row].append((int(col),int(y)))
        pos2[col].append((int(row),int(y)))
    for k,v in pos.items():
        pos[k].sort(key=lambda x:x[0])
    for k,v in pos2.items():
        pos2[k].sort(key=lambda x:x[0])
    return pos,pos2


def calc(pos,pos2):
    res=defaultdict(int)
    for row,v in pos.items():
        for col, y in pos2.items():  # b的每一列
            mx, mn = -inf, inf
            for j, x in v:  # j:a的row行的每一列
                i=bisect_left(y,j,key=lambda x:x[0])
                if i>=len(y) or y[i][0]!=j:
                    continue
                mx=max(mx,x*y[i][1])
                mn=min(mn,x*y[i][1])
            if mx<0:
                mx=0
            if mn>0:
                mn=0
            res[row]+=mx+mn
    ans=-inf
    for k,v in res.items():
        if v>ans:
            ans=v
    return ans

pos=rec(2,4,a)[0]
pos2=rec(4,3,b)[1]
print('(4a)=',calc(pos,pos2))

pos=rec(10**6,10**6,c)[0]
pos2=rec(10**6,10**6,d)[1]
print('(4b)=',calc(pos,pos2))

pos=rec(10**6,10**6,e)[0]
pos2=rec(10**6,10**6,f)[1]
print('finish')
# print(len(pos),len(pos2))
#print(calc(pos,pos2))

