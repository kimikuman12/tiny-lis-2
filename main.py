from bisect import*
import os
d=os.getenv('MAKEFUN_INPUT_DIR','/input')
f=os.listdir(d)[0]
a=[*map(int,open(d+'/'+f).read().split())]
i=1;o=''
for _ in[0]*a[0]:
 n=a[i];i+=1;t=[]
 for x in a[i:i+n]:
  j=bisect_left(t,x)
  t[j:j+1]=x,
 i+=n;o+=f'{len(t)}\n'
open('/output/'+f[:-3]+'.out','w').write(o)
