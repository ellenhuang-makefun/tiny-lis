from bisect import*
from glob import*
f=glob('/input/*')[0]
a=map(int,open(f).read().split())
s=''
for _ in[0]*next(a):
 d=[]
 for x in[next(a)for _ in[0]*next(a)]:i=bisect_left(d,x);d[i:i+1]=x,
 s+=f'{len(d)}\n'
open('/output/'+f[7:-2]+'out','w').write(s)