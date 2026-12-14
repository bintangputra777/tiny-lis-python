from glob import*
from bisect import*
f=glob('/input/*')[0]
d=map(int,open(f).read().split())
o=''
for _ in[0]*next(d):
 t=[]
 for x in map(next,[d]*next(d)):
  i=bisect_left(t,x)
  t[i:i+1]=[x]
 o+=f'{len(t)}\n'
open('/output/'+f[7:-2]+'out','w').write(o)
