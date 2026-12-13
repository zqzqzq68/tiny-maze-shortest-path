import os
f=os.listdir('/input')[0]
a=open('/input/'+f).read().split();i=1;o=''
while i<len(a):
 r,c=map(int,a[i:i+2]);g='#'.join(a[i+2:i+2+r]);i+=2+r;n=len(g);d=[-1]*n;q=[g.index('S')];d[q[0]]=0
 for x in q:
  for y in x-1,x+1,x-c-1,x+c+1:
   if 0<=y<n and'#'!=g[y]and d[y]<0:d[y]=d[x]+1;q+=[y]
 o+=str(d[g.index('E')])+'\n'
open('/output/'+f[:-2]+'out','w').write(o)
