from glob import*
p,=glob('/input/*')
t=open(p).read().split()[1:]
o=""
while t:
 r,c=map(int,t[:2]);t=t[2:];g='#'.join(t[:r]);t=t[r:];q=[g.find('E')];d={q[0]:0}
 for x in q:
  for y in x-1,x+1,x-c-1,x+c+1:
   if-1<y<len(g)and g[y]!='#'and y not in d:d[y]=d[x]+1;q+=[y]
 o+=f"{d.get(g.find('S'),-1)}\n"
open('/output/'+p[7:-2]+'out','w').write(o)
