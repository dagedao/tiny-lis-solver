from bisect import*
from glob import*
f=glob('/input/*')[0]
a=map(int,open(f).read().split())
w=open('/output/%sout'%f[7:-2],'w')
for _ in[0]*next(a):
 t=[]
 for _ in[0]*next(a):
  x=next(a);i=bisect_left(t,x);t[i:i+1]=x,
 print(len(t),file=w)
