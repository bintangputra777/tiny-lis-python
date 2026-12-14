import os,bisect
a=os.listdir('/input')[0];d=[*map(int,open('/input/'+a).read().split())];p=1;o=[]
while p<len(d):
 t=[];n=d[p];p+=1
 for x in d[p:p+n]:
  j=bisect.bisect_left(t,x);t[j:j+1]=[x]
 p+=n;o+=str(len(t)),
open('/output/'+a[:-2]+'out','w').write('\n'.join(o))
